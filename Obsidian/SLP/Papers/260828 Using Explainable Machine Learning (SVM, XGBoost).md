Kumar, Rao and Myla (28 Aug 2026) | [IEEE](https://ieeexplore.ieee.org/document/11742667)

*Citation* Challa Bharath Kumar., et al. “Speech-Based Early Detection of Alzheimer’s Disease Using Explainable Machine Learning and Ensemble Methods”. Medicon Engineering Themes 11.2 (2026): 17-26.

**Summary:** Kumar et al. use SVM (RBF kernel) and XGBoost with a soft voting SX Fusion classifier, using the features MFCC, Zero Cross Rate, Spectral Centroid (purely speech based). They classify for dementia and non-dementia classes.
![[Pasted image 20261209200804.png]]

- **classification:** AD and non-AD
- **dataset:** not mentioned
- **metrics:** F1, accuracy, precision, recall
- **methodology**: uses SVM and XGBoost with a SX Fusion classifier ([soft voting](https://medium.com/@awanurrahman.cse/understanding-soft-voting-and-hard-voting-a-comparative-analysis-of-ensemble-learning-methods-db0663d2c008) scheme)
	- SX Fusion was enhanced by POS method
	- standardize length of signal to specific time window
	- soft voting via sum of probabilities and then taking average P total = (P svm + P xgb)/2
	- uses POS (parts-of-speech tagging) to optimize result
- **features**: MFCC, Zero Cross Rate, Spectral Centroid

- SHAP algorithm to estimate importance and contribution of features (model interpretation)
- p. 3; critiqueing other approaches "They employ single model techniques, have limited generalization on multiple datasets, and have inadequate feature representation"
- MFCC, Zero Cross Rate and Spectral Centroid (among others) were chosen to "ensure that both spectral and temporal properties would be considered"
- p.3; "first model focuses on establishing decision boundaries that cannot be linear, while the latter one helps capture relationships among features."
- classify dementia and non-dementia

![[Pasted image 20261209200818.png]]

