"""Shared helpers for the SLP language basics labs (04_01, 04_02).

Data:
- IMDB movie reviews (HF `stanfordnlp/imdb`), stratified subsample, binary sentiment.
- CoNLL-2003 (HF `tomaarsen/conll2003`), English news with gold POS and NER tags.
"""

import os
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

# embeddings are cached here, outside the repo (override with SLP_CACHE)
CACHE_DIR = Path(os.environ.get('SLP_CACHE', Path.home() / '.cache' / 'slp_labs'))

NER_LABELS = ['O', 'B-PER', 'I-PER', 'B-ORG', 'I-ORG', 'B-LOC', 'I-LOC', 'B-MISC', 'I-MISC']


def cached(name, fn):
    """Compute `fn()` once and store the result in CACHE_DIR/name.joblib."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    path = CACHE_DIR / f'{name}.joblib'
    if path.exists():
        return joblib.load(path)
    result = fn()
    joblib.dump(result, path)
    return result


def ensure_nltk():
    """Download the NLTK resources used in the labs (no-op if already present)."""
    import nltk

    for resource in ['wordnet', 'omw-1.4', 'averaged_perceptron_tagger_eng']:
        nltk.download(resource, quiet=True)


def load_imdb(n_train=4000, n_test=1000, seed=42):
    """Return (train, test) DataFrames with columns `text` and `label` (1 = positive).

    Both splits are class-balanced subsamples of the official IMDB train / test split.
    """
    from datasets import load_dataset

    def sample(split, n):
        df = load_dataset('stanfordnlp/imdb', split=split).to_pandas()
        df['text'] = df.text.str.replace('<br />', ' ', regex=False)
        per_class = n // 2
        parts = [g.sample(per_class, random_state=seed) for _, g in df.groupby('label')]
        return pd.concat(parts).sample(frac=1, random_state=seed).reset_index(drop=True)

    return sample('train', n_train), sample('test', n_test)


def load_conll_test(n=500):
    """Return the first `n` sentences of the CoNLL-2003 test split as a DataFrame.

    Columns: tokens (list[str]), pos (list[str], Penn Treebank), ner (list[str], BIO labels).
    """
    from datasets import load_dataset

    ds = load_dataset('tomaarsen/conll2003', split=f'test[:{n}]')
    pos_names = ds.features['pos_tags'].feature.names
    ner_names = ds.features['ner_tags'].feature.names
    return pd.DataFrame({
        'tokens': ds['tokens'],
        'pos': [[pos_names[i] for i in tags] for tags in ds['pos_tags']],
        'ner': [[ner_names[i] for i in tags] for tags in ds['ner_tags']],
    })


def get_device():
    import torch

    if torch.cuda.is_available():
        return 'cuda'
    if torch.backends.mps.is_available():
        return 'mps'
    return 'cpu'


def bert_features(texts, model_name='distilbert-base-uncased', max_length=256, batch_size=32):
    """Frozen BERT features: returns (cls, mean) arrays of shape (n_texts, hidden_size).

    `cls` is the hidden state of the first token, `mean` the attention-masked mean over all tokens.
    """
    import torch
    from tqdm.auto import tqdm
    from transformers import AutoModel, AutoTokenizer

    device = get_device()
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModel.from_pretrained(model_name).to(device).eval()
    cls_out, mean_out = [], []
    for start in tqdm(range(0, len(texts), batch_size)):
        batch = tokenizer(list(texts[start:start + batch_size]), padding=True, truncation=True,
                          max_length=max_length, return_tensors='pt').to(device)
        with torch.no_grad():
            hidden = model(**batch).last_hidden_state
        mask = batch['attention_mask'].unsqueeze(-1)
        cls_out.append(hidden[:, 0].cpu().numpy())
        mean_out.append(((hidden * mask).sum(1) / mask.sum(1)).cpu().numpy())
    return np.concatenate(cls_out), np.concatenate(mean_out)


def make_ner(model_name='dslim/bert-base-NER'):
    """HF token-classification pipeline that merges word pieces into entity spans.

    `stride` lets the pipeline process texts longer than the 512 token limit of BERT in overlapping windows.
    """
    from transformers import pipeline

    return pipeline('token-classification', model=model_name, aggregation_strategy='simple',
                    stride=64, device=get_device())


def ner_spans_for_tokens(ner, tokens_list, batch_size=32):
    """Run `ner` on pre-tokenised sentences and map the character offsets back to token indices.

    Returns one set of (start, end, type) per sentence, `end` exclusive, in token positions.
    """
    texts, bounds = [], []
    for tokens in tokens_list:
        starts, pos = [], 0
        for tok in tokens:
            starts.append(pos)
            pos += len(tok) + 1
        texts.append(' '.join(tokens))
        bounds.append((starts, [s + len(t) for s, t in zip(starts, tokens)]))

    spans = []
    for entities, (starts, ends) in zip(ner(texts, batch_size=batch_size), bounds):
        found = set()
        for ent in entities:
            first = next(i for i, e in enumerate(ends) if e > ent['start'])
            last = max(i for i, s in enumerate(starts) if s < ent['end'])
            found.add((first, last + 1, ent['entity_group']))
        spans.append(found)
    return spans


def clean_entities(entities, text):
    """Tidy up the output of the NER pipeline for use on running text.

    Entities are expanded to whole words (the model sometimes returns word pieces, e.g. for lower-cased text),
    stripped of surrounding punctuation, and entities that touch or overlap are merged.
    Returns a list of dicts with `start`, `end`, `entity_group` and `word`, sorted by position.
    """
    import re

    spans = []
    for ent in sorted(entities, key=lambda e: e['start']):
        start, end = ent['start'], ent['end']
        while start > 0 and re.match(r'\w', text[start - 1]) and re.match(r'\w', text[start]):
            start -= 1
        while end < len(text) and re.match(r'\w', text[end - 1]) and re.match(r'\w', text[end]):
            end += 1
        while start < end and not re.match(r'\w', text[start]):
            start += 1
        while end > start and not re.match(r'\w', text[end - 1]):
            end -= 1
        if start >= end:
            continue
        if spans and start <= spans[-1]['end']:
            spans[-1]['end'] = max(end, spans[-1]['end'])
        else:
            spans.append({'start': start, 'end': end, 'entity_group': ent['entity_group']})
    for span in spans:
        span['word'] = text[span['start']:span['end']]
    return spans
