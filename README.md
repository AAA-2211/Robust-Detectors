# DLC Assignment 1: Intrusion Detection on CIC-IDS2017

Team: <TEAM NAME>
Members: <Alina Sherubayeva>, <Adiyana Marat>, <Alina Ashirova>

We build a leakage-free pipeline on CIC-IDS2017 and train three detectors
(Logistic Regression, Gradient Boosting, MLP) for a binary task:
BENIGN = 0, any attack = 1.

## Files

| File | What it does |
|---|---|
| `assignment1_1_2.ipynb` | Tasks 1-2: load the CSV files, clean them, look at the data |
| `assignment1_3_4.ipynb` | Tasks 3-4: leakage-free split and preprocessing, baselines, MLP (3 seeds) |
| `assignment1_5_6.ipynb` | Task 5: test evaluation and error analysis. Task 6: leakage experiment |
| `report.pdf` | Report |
| `split_manifest.csv` | Row IDs of the train / validation / test split |

## The dataset is not included

Download `MachineLearningCSV.zip` from the CIC-IDS2017 page and unzip it.
Set `DATA` in the first code cell to the folder with the 8 CSV files
(`MachineLearningCVE`). Do not copy the dataset into this repository.

## How to run

1. Python 3.10+ with: `numpy pandas scikit-learn torch matplotlib jupyter`.
2. Run the notebooks in this order: `1_2`, then `3_4`, then `5_6`.
   Notebook 3_4 saves the models (`models_34/mlp_42.pt`, `mlp_43.pt`,
   `mlp_44.pt`) and `split_manifest.csv`. Notebook 5_6 loads them.
3. Fixed seeds: split seed 42, MLP seeds 42, 43, 44.

Needs about 16 GB RAM. On our PC the whole pipeline runs in a few minutes.

## Pipeline

1. Drop duplicate columns and `Destination Port`.
2. Remove duplicate rows (630,958 copies and 622 rows with conflicting labels).
3. Stratified split 70 / 15 / 15 (seed 42).
4. Fit imputer, variance filter and scaler on the **train set only**
   (69 features left).
5. Check that no row appears in two splits (hash overlap = 0).

## Models and evaluation rule

- Logistic Regression (balanced class weights)
- HistGradientBoosting
- MLP 69-64-32-1, dropout 0.15, 6,593 parameters

For each model, one threshold is chosen on the validation set (best F1) and
used unchanged on the test set. The test set is scored once. The best model
is chosen by validation PR-AUC.

## Main results (test set)

| Model | PR-AUC | F1 | False positive rate |
|---|---|---|---|
| Logistic Regression | 0.9737 | 0.933 | 1.33% |
| Gradient Boosting | 0.9994 | 0.997 | 0.037% |
| MLP (seed 44) | 0.9985 | 0.985 | 0.19% |

- Boosting is best on validation and on test.
- Weak spots: Bot (82 of 210 missed), and rare attacks
  (Infiltration 3/5, SQL Injection 0/3, Heartbleed 0/1 found).

## Task 6: leakage experiment

A naive pipeline (no deduplication, preprocessing fitted on all data,
random split of raw rows) gives slightly different numbers. 24.43% of its
test rows have an exact copy in train. Its PR-AUC is 0.99984 vs 0.99939
for the clean pipeline. The difference is small here, but the clean error
is several times larger, so the naive numbers hide part of the error.

## AI use

See Appendix B of the report.
