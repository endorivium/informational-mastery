**get label from @ID**
```
            label_lines = [line.strip('@ID:\t') for line in lines if line.startswith("@ID") and not "Investigator" in line] # filter out ID line, ignore Investigator lines
            for line in label_lines:
                print(line)
                if "patient_ad" in line:
                    transcripts_labels.append("AD")
                elif "patient_mci" in line:
                    labels.append("MCI")
                elif "control" in line:
                    labels.append("HC")
                else:
                    print("Error! No label found! " + filename)
```

**pylangacq version of reading cha files**
```
# Load .cha files from path, takes all files from
data = plcq.read_chat(path)

# Extract words, utterances, or headers
transcripts = data.words(by_file=True)
utterances = data.utterances(by_file=True)
headers = data.headers()
```

**code for reading cha file for transcript and label**
```
transcript_label_dict = {"labels": [],
                        "transcript": []}
for root, subfolders, filenames in os.walk(path + "\\parlo_dataset"):
    for filename in filenames:
        if not filename.endswith(".cha"):
            continue
        filepath = os.path.join(root, filename)
        with open(filepath, mode='r', encoding='utf-8') as f:
            lines = f.readlines()
        transcript_lines = [line.strip('*PAR:\t') for line in lines if line.startswith("*PAR")]
        transcript = ' '.join(transcript_lines) # concat transcripts per file into single string
        transcript = re.sub('[^a-zA-ZäöüÄÖÜß]', ' ', transcript) # only keep alphabet
        transcript = ' '.join(transcript.split()) # remove whitespace
      transcript_label_dict["labels"].append(os.path.basename(os.path.normpath(root))) # assign label via path
        transcript_label_dict["transcript"].append(transcript)
```