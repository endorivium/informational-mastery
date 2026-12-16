# Speech
- vad chunker
	- zwei wörter in 1002_animal.wav in der mitte rausgeschnitten (igel, hahn) und als pausen markiert **gelöst MIN_SECONDS von 1.0 auf 0.5 gestellt**
	- lachen extrahiert (letztes segment)
	- 1008_boston.wav ignoriert zwei wörter im letzten segmet (auto, kleiderbügel)![[Pasted image 20261215164445.png]]

- check if exclusion of longest and shortest quantile removes too much data

**tasks:** pictdes, animal
**speech segmentation:** 11m
![[Pasted image 20261215173113.png]]
**Note**
- VADChunker sometimes doesn't catch segments within the animal task

# Text
- during preprocessing, these recording were found to have no label whatsoever
```
Error! No label found! 1144_pictdes.cha
Error! No label found! 1094_pictdes.cha
Error! No label found! 1123_pictdes.cha
Error! No label found! 1154_pictdes.cha
Error! No label found! 1160_pictdes.cha
Error! No label found! 862_pictdes.cha
Error! No label found! 891_pictdes.cha
Error! No label found! 905_pictdes.cha
Error! No label found! 955_pictdes.cha
Error! No label found! 967_pictdes.cha
Error! No label found! 1006_pictdes.cha
Error! No label found! 1048_pictdes.cha
Error! No label found! 1055_pictdes.cha
Error! No label found! 931_pictdes.cha
```
**lemmatization:** 9min

**To Do**
- **Feature Extraction:** based on the Martinc methodology [github | line 124 to 157 ](https://github.com/matejMartinc/ADReSSchallenge/blob/master/cross_validation.py), we want to extract the following TF-IDF features (p. 2 in paper):
	- unigram
	- bigram
	- char4gram
	- universal dependency (UD)
- Unigram, bigram and char4gram can be extracted based on !PAR from the excel file
- UD is already within the excel file as !UD
- there are three more features but some of them are part of their dataset or not extractable in a German dataset: suffix tokens, POS tag bigrams, grammatical dependency (GRA)

- **Classifier:** the XGBoost classifier should use all previously mentioned features to predict the target (target column), using stratified k fold cross validation
- when both models are done, their predictions should be combined using a soft voting scheme (late fusion)

- **Note:** record the hyperparams that were found, so that we can report them