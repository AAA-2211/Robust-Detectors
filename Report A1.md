Assignment 1
Team: AAA    
Authors: Alina Sherubayeva, Adiyana Marat, Alina Ashirova    
Course: Deep Learning in Cybersecurity
Abstract
A vendor says its attack detector is 99.9% accurate on the CIC-IDS2017 dataset. We tested this claim. We cleaned the data, removed repeated rows, and split it into three parts that share no rows. We trained three models: logistic regression, gradient boosting and a small neural network (MLP). Gradient boosting was the best (PR-AUC 0.9994, 0.037% false alarms). The neural network got 0.9985 and logistic regression 0.9737. A 99.9% accuracy is easy to get. A model that always says "normal traffic" already gets 84.7%. So accuracy alone does not prove much. We also tried a wrong pipeline, where 24.4% of the test rows were also in the training data.
1. Introduction
An intrusion detection system looks for attacks in network traffic. On CIC-IDS2017 almost every model gets more than 99% accuracy. One reason is that the data has many identical rows. If one copy is used for training and another for testing, the model is tested on something it has already seen. This is called data leakage, and it makes results look better than they are. In this report we build a clean pipeline, compare three models, and measure what a leaky pipeline changes.
2. Data
We used the eight CSV files of CIC-IDS2017 (MachineLearningCSV). Together they have 2,830,743 flows and 78 features. Each flow has a label: BENIGN or one of 14 attack types. The audit (Appendix A, Fig. A1-A3) found these problems:
•	Duplicates: 331,200 exact copies, and 719 groups of identical feature vectors that have different labels.
•	Bad values: 1,358 NaN and 4,376 infinite values in Flow Bytes/s and Flow Packets/s. Some columns that cannot be negative contain negative numbers.
•	Useless columns: 8 constant columns and 14 columns that are copies of other columns (for example Fwd Header Length.1).
•	Broken labels: 2,180 web attack labels contain a broken character.
•	Destination Port is a feature. Some attacks always use the same port, so a model could learn the port and not the behaviour.
The most dangerous problem is the duplicates, because they put the same flow in both train and test and make the test result too good. Monday contains only benign traffic. It is useful as a clean example of normal behaviour.
3. Method
Cleaning and splitting. We did the steps in this order, because each step depends on the one before:
•	Removed 15 duplicate columns and Destination Port.
•	Marked infinite values and impossible negative values as missing.
•	Fixed the broken characters in the web attack labels.
•	Removed 630,958 exact duplicates and 622 rows with conflicting labels (their true label is unknown). 2,199,163 flows remained.
•	Split into train 1,539,414 / validation 329,874 / test 329,875 (70/15/15), keeping the same share of each label (seed 42).
•	Fitted the imputer (median), the constant-feature filter and the scaler on the training set only. This left 69 features.
Proof of independence: we hashed every feature vector. No hash appears in more than one split (overlap 0 / 0 / 0, Fig. A7). The split is saved in split_manifest.csv.
Models. Logistic regression (with class weights) and HistGradientBoosting were tuned on validation PR-AUC using a 100,000-row sample of the training set (Fig. A8), then trained on all training data. The MLP has two hidden layers (64 and 32 units), ReLU and dropout 0.15, with 6,593 parameters. We wrote the training loop ourselves. We used Adam with weight decay and the loss BCEWithLogitsLoss with pos_weight = 5.54 (number of benign flows divided by number of attack flows), so a missed attack costs about as much as a false alarm. We stopped on validation PR-AUC and kept the best checkpoint. We trained three seeds (42, 43, 44).
Evaluation rule. For each model we chose one threshold on the validation set (the one with the highest F1) and used it unchanged on the test set. The test set was scored once.
4. Results
Table I. Test set results (threshold chosen on validation).
Model	PR-AUC	F1	Precision	Recall	FPR	Train time (s)	Inference (ms/10k flows)
Logistic regression	0.9737	0.933	0.927	0.940	1.33%	37.1	0.64
Gradient boosting	0.9994	0.997	0.998	0.996	0.037%	14.6	7.63
MLP (seed 44)	0.9985	0.985	0.989	0.982	0.19%	29.5	1.95

Gradient boosting is the best model (Table I). The MLP is close, and logistic regression is the weakest. We trained the MLP three times with different random seeds. The test PR-AUC was 0.99833 with a spread (standard deviation) of 0.00023, so the seed changes the result very little. The gap between the MLP and boosting is 0.0009, which is small too. Fig. 1 shows that the validation score was still going up at epoch 12, our limit. A longer training could help the MLP a bit.
 
Is the MLP worth it? Boosting trains faster (15 s against 29 s) and scores slightly higher. It is a little slower when predicting. So here the MLP has no advantage. Trees work well on this kind of data because the features are counts and rates, and a simple rule such as "no reply packets" is easy for a tree. Logistic regression is weaker because the problem is not a straight-line problem.
Errors. The confusion matrix of boosting is in Fig. 2: 50,207 attacks found, 220 missed, 102 false alarms. For a SOC with 1 million flows per day, the false alarm rate means about 309 false alarms per day for boosting, 1,640 for the MLP and 11,300 for logistic regression.
 

Attack	Detected / total	Recall
DoS Hulk	25,823 / 25,904	0.997
DDoS	19,199 / 19,202	1.000
DoS GoldenEye	1,531 / 1,543	0.992
FTP-Patator	889 / 890	0.999
DoS slowloris	805 / 806	0.999
DoS Slowhttptest	776 / 784	0.990
SSH-Patator	480 / 483	0.994
PortScan	275 / 278	0.989
Web Attack Brute Force	206 / 220	0.936
Bot	128 / 210	0.610
Web Attack XSS	92 / 98	0.939
Infiltration (few examples)	3 / 5	-
Web Attack SQL Injection (few examples)	0 / 3	-
Heartbleed (few examples)	0 / 1	-

The model finds almost all big attacks. It misses many Bot flows (82 of 210) and some web attacks. Infiltration, SQL Injection and Heartbleed have only a few test flows, so we draw no conclusions about them. We looked at ten missed attacks and ten false alarms (Fig. A18). Many missed attacks are short flows with no reply and no data, so they look like normal traffic. For 8 of the 11 features we checked, the missed attacks are closer to normal traffic than to the detected attacks. This is only a small sample, so it is a guess, not a proof. Logistic regression and the MLP miss almost all web attacks (recall 0.00 to 0.09).
The vendor claim. Our boosting model reaches 99.90% accuracy, so the number is possible. But always saying "normal" gives 84.7%, and the weak logistic regression gives 97.95%. Accuracy hides problems: 39% of Bot flows are missed. That is why PR-AUC is our main metric. It looks only at the attack class, so many easy normal flows do not make it look better.
5. Leakage experiment
We built a deliberately wrong pipeline: no removal of duplicates, scaler and imputer fitted on all data, and a random split of the raw rows. We used the same features, the same boosting settings and the same threshold rule. In this naive split, 103,740 of 424,612 test rows (24.4%) have an exact copy in the training set. It is 20.6% of the benign rows and 40.1% of the attack rows. In the clean pipeline this number is 0.


Metric	Naive (leaky)	Clean	Difference
PR-AUC	0.99984	0.99939	+0.00044
F1	0.99683	0.99680	+0.00003
Precision	0.99617	0.99797	-0.00181
Recall	0.99750	0.99564	+0.00186
FPR	0.00094	0.00037	+0.00058
ROC-AUC	0.99996	0.99982	+0.00014
Accuracy	0.99875	0.99902	-0.00027

The naive pipeline is better on PR-AUC, ROC-AUC and recall. The biggest change is in PR-AUC and ROC-AUC: the clean error is 3.7 and 4.7 times bigger. Accuracy hardly changes because most flows are easy normal flows. Precision and false alarms are not better in the naive pipeline, because its test set is a different sample and its threshold is different. The effect is small because boosting is already almost perfect on clean data. So leakage does not always help a lot. Still, the naive numbers must not be reported. They show how well the model remembers flows it has seen, not how well it finds new attacks, and a quarter of its test set was seen before.
How can a reviewer find this problem in a paper? Warning signs: a random split of flow rows, no mention of removing duplicates, preprocessing done before the split, accuracy near 99.9% without PR-AUC or false alarm rate, no overlap check, and no results per attack type.
6. Discussion and limitations
•	We used one split and three MLP seeds. Differences of about 0.001 PR-AUC are inside the noise.
•	The MLP stopped at the 12-epoch limit, not by early stopping, and it is small. A longer training could be better.
•	Tuning used a small grid and a sample of the training data.
•	Known label errors of CIC-IDS2017 were not corrected. All attacks come from one testbed, so we cannot say how the models work on other networks.
•	We removed Destination Port on purpose. With it the scores would be higher, but less trustworthy.
•	Infiltration, SQL Injection and Heartbleed have fewer than 10 test flows each.
•	Timings come from one computer: [write your hardware here].
7. Conclusion
With a clean, leak-free pipeline, gradient boosting finds attacks in CIC-IDS2017 best (PR-AUC 0.9994, 0.037% false alarms). The MLP is close (0.9985) but not better, and it is not worth the extra effort here. A 99.9% accuracy is not proof of a good detector, because a model that always says "benign" gets 84.7%, and even our best model misses 39% of Bot flows. A leaky pipeline put copies of 24.4% of the test rows into training. For our model the effect on the metrics was small, but clean splits are the only honest way to report results.
References
[1] R. Engelen, V. Rimmer, W. Joosen, "Troubleshooting an Intrusion Detection Dataset: the CICIDS2017 Case Study," 2021.
[2] D. Arp et al., "Dos and Don'ts of Machine Learning in Computer Security," USENIX Security, 2022.
[3] I. Sharafaldin, A. H. Lashkari, A. A. Ghorbani, "Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization," ICISSP, 2018.
 
Appendix A. Evidence (screenshots)
 
Fig. A1. Task 1: label distribution per day
 
Fig. A2. Task 1: duplicates and conflicting labels
 
Fig. A3. Task 1: audit table
 
Fig. A4. Task 2: columns removed, rows before and after deduplication
 
Fig. A5. Task 2: split sizes and label counts
 
Fig. A6. Task 2: preprocessing pipeline, fit on train, transform on validation and test
 
Fig. A7. Task 2: overlap check between splits and split manifest
 
Fig. A8. Task 3: hyperparameter search and validation PR-AUC for every value
 
Fig. A9. Task 3: final fit on the full training set
 
Fig. A10. Task 4: MLP class and parameter count
 
Fig. A11. Task 4: training loop with early stopping
 
Fig. A12. Task 4: three seeds, results and timing
 
Fig. A13. Task 4: learning curves
 
Fig. A14. Task 4: mean and standard deviation over seeds
 
Fig. A15. Task 5: test evaluation and metric table
 
Fig. A16. Task 5: confusion matrix of the best model
 
Fig. A17. Task 5: recall per attack label with counts
 
Fig. A18. Task 5: error analysis, false negatives and false positives
 
Fig. A19. Task 5: false alarms per day and accuracy
 
Fig. A20. Task 6: naive pipeline code
 
Fig. A21. Task 6: test rows with a copy in the training set
 
Fig. A22. Task 6: naive and clean metrics side by side
 
Appendix B. Contributions and disclosure
Contributions
- Alina Ashirova: Implemented the final test-set evaluation, validation threshold selection, per-attack recall analysis, and misclassification inspection (Task 5), as well as the data leakage experiment (Task 6); compiled, wrote, and formatted the IEEE report and prepared the README.md documentation.  
- Adiyana Marat: Tuned and trained the classical baseline models (Task 3) and implemented, trained, and evaluated the PyTorch MLP intrusion detector with early stopping and multi-seed runs (Task 4). 
- Alina Sherubayeva: Initialized the shared GitHub repository and Google Colab workspace, performed raw dataset auditing (Task 1), implemented the leakage-free data cleaning, deduplication, split overlap verification, and preprocessing pipeline (Task 2), and assisted with integration and debugging across the pipeline. 
Disclosure
- Data, Code, and Templates: All experiments were conducted on the official CIC-IDS2017 dataset (MachineLearningCSV archive) using open-source Python libraries (PyTorch, scikit-learn, pandas, NumPy, and matplotlib). The report follows the IEEE conference template. No external codebases or pre-trained models were reused.

