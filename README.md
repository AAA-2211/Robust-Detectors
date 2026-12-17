# DLC Assignment 1

**Team AAA:** Alina Sherubayeva, Adiyana Marat, Alina Ashirova  
**Course:** Deep Learning in Cybersecurity

We compare logistic regression, histogram gradient boosting, and a PyTorch MLP on CIC-IDS2017. We audit and clean the data, prepare train, validation, and test sets, and check for duplicate rows across the splits.

## Notebooks

- [`assignment1_1_2.ipynb`](assignment1_1_2.ipynb) — Tasks 1–2: data audit, cleaning, splitting, and preprocessing.
- [`assignment1_3_4.ipynb`](assignment1_3_4.ipynb) — Tasks 3–4: classical baselines and MLP training.
- [`assignment1_5_6.ipynb`](assignment1_5_6.ipynb) - Tasks 5–6 cover test evaluation and the leakage experiment.

## Run in Google Colab

1. Extract the eight CSV files from CIC-IDS2017 `MachineLearningCSV.zip` and upload them to `/content` in Colab. The source dataset is stored separately.
2. Open `assignment1_1_2.ipynb` and run from the **Assignment 1** heading through Task 2. This creates the data splits and `split_manifest.csv`.
3. Copy the code cells from `assignment1_3_4.ipynb` below Task 2 in the **same Colab notebook** and run them in order. The model cells use the variables created in Task 2.
4. Continue with Tasks 5–6 in the same session. Download the executed notebook with visible outputs and `split_manifest.csv` from that run.

## Reproducibility

- Dataset: [CIC-IDS2017](https://www.unb.ca/cic/datasets/ids-2017.html), eight flow CSV files.
- Split: 70% training, 15% validation, 15% test, stratified by the original labels.
- Seeds: `42` for splitting and baseline experiments, `42`, `43`, and `44` for the MLP.
- Libraries: NumPy, pandas, scikit-learn, PyTorch, matplotlib, joblib, and threadpoolctl.
- Recorded Tasks 3–4 run: macOS 14.6.1 on x86-64 CPU, scikit-learn 1.6.1, PyTorch 2.2.2.
- Approximate CPU runtime: allow several minutes. In the recorded run, the final baseline fits took about 98 s and 36 s, and each MLP seed took about 27 s.
- Task 2 check: 2,199,163 cleaned rows, 69 features after preprocessing, and zero pairwise overlaps before and after preprocessing.
