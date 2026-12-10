Oiza-Zapata and Gallardo-Antolin (31 May 25) | [mdpi]([https://doi.org/10.3390/electronics14112248](https://doi.org/10.3390/electronics14112248)

**Summary:**

- baseline results of the models
![[Pasted image 20261209201047.png]]

- p.2 "(In the scenario of limited data set both in scope and availability,) traditional ML models are frequently preferred over computationally intensive Deep Learning (DL) approaches due to their comparatively lower labeled data and resource demands"
- using higher quality features (meaning unique features that each contribute a lot to the prediction) improves the model's robustness and identification of potential biases in the data and improves human confidence in the model since it is simpler, easier to understand (p.2)
- want to optimize system to reduce computational cost by selecting most reliable speech segments and acoustic features, maximize efficiency by eliminating redundancies, retaining only informative speech seg and features
- *SHAP* for feature selection and model interpretability, *Mutual Information*
- p.6 "acoustic and prosodic speech properties have proven to be reliable biomarkers to differentiate subjects with Alzheimer's Disease from healthy controls"
- p.8 class label is assigned to each patient based on majority vote from predictions of the patient's segments
- tested LR, SVM (linear, Gaussian), Random Forest, XGBoost
- did preliminary tests (base results), then with different quantiles (longest/shortest segments) removed
- used XGBoost for last test where they employed SHAP and Mutual Information to select features
	- found that SHAP has an advantage over MI, achieving a higher F1 using only 32 features selected via SHAP and excluding the 10th quantile of short audio samples
	- whereas MI did not have any feature selection that exceeded the performance of baseline

- **classification**: AD vs non-AD
- **dataset**: uses *ADReSS dataset*; 78 non-AD 1955 segments, 78 AD 2122 segments
	- used simple voice activity detection algo to segment signal, max duration 10s
	- denoised the samples
	- train: 108 speakers (2834 seg), test: 48 speakers (1243 seg)
- **metric**: F1, specificity, sensitivity, confusion matrix, Clinical Utility Index (positive and negative)

- **methodology**
	- extract features
	- model training on full set of features
	- data and feature selection
	- optimized model training on selected features
- **models:** LR, SVM (linear, Gaussian), Random Forest, XGBoost p.6
- **features** (88 features) p.5
	- eGeMAPSv2 (extended) feature set (openSMILE)
		- 40 acoustic descriptors
	- extracted on frame-by-frame basis
	- shortest and longest segments are removed p.6
- **implementation:** 
	- all models via scikitlearn, XGBoost via XGBoost package
	- hyperparam tuning via grid search with cross-validation (StatifiedGroupKFold, five splits)
		- optimized LR and Linear SVM regularization, 
		  Gaussian SVM penalty param and kernel coefficient, 
		  Random Forest and XG Boost number of estimators and max depth

![[Pasted image 20261209201436.png]]

![[Pasted image 20261209205824.png]]

**AD Effects on Speech** (p.3)
- decreased articulatory precision and speech fluency (degrade speech intelligibility)
- diminished prosodic variation (more monotonous tone)
- reduced vocabulary, loss of word meaning, reduced coherence in discourse
- p.15 "characteristics are [35–37] (1) altered prosodic features, such as pitch variability, which leads to a more monotonous voice, and speech intensity (loudness), which produces a weaker voice; (2) distortions in voice quality, such as increased breathiness, hoarseness, and creakiness; (3) reduced articulation precision, which causes a decline in the clarity of speech sounds and, thus, in the overall intelligibility; and (4) slower speech rate and increased pauses and hesitations, which disrupt the natural speech fluency."