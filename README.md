# Assignment 1

**Course:** Deep Learning in Cybersecurity  
**Team AAA:**  Alina Sherubayeva, Adiyana Marat, Alina Ashirova

We use CIC-IDS2017 to classify network flows as benign (`0`) or attack (`1`). We keep the original attack labels for error analysis. The project compares logistic regression, histogram gradient boosting, and a PyTorch multilayer perceptron (MLP). It also measures what happens when exact copies cross the train–test boundary.

## Notebooks

| Notebook | Contents |
| --- | --- |
| [assignment1_1_2.ipynb](assignment1_1_2.ipynb) | Data audit, cleaning, stratified splits, train-only preprocessing, and overlap checks |
| [assignment1_3_4.ipynb](assignment1_3_4.ipynb) | Baseline model selection and MLP training with three random seeds |
| [assignment1_5_6.ipynb](assignment1_5_6.ipynb) | Threshold selection, test metrics, per-attack errors, and the leakage experiment |

## Dataset and Colab setup

1. Download `MachineLearningCSV.zip` and `MachineLearningCSV.md5` from the [CIC-IDS2017 dataset download page](https://cicresearch.ca/CICDataset/CIC-IDS-2017/). If both files are in `/content`, verify the archive in a Colab code cell with `!cd /content && md5sum -c MachineLearningCSV.md5`. An `OK` result confirms the archive matches the published checksum.
2. Extract the archive. Upload the eight `.pcap_ISCX.csv` files directly to `/content` using Colab’s **Files → Upload**. The loading cell scans `/content` and prints `8 csv files found.` before it reads the data. Keep the dataset outside the repository and the submission archive.
3. Use a Python 3.10+ runtime with pandas, NumPy, scikit-learn, PyTorch, matplotlib, joblib, and threadpoolctl. If an import is missing, run `%pip install pandas numpy scikit-learn torch matplotlib joblib threadpoolctl` in a code cell. The saved Tasks 3–4 run logs scikit-learn 1.6.1 and PyTorch 2.2.2 on a macOS x86-64 CPU. A CPU is sufficient. The assignment recommends 16 GB RAM for the full dataset. Runtime varies with the machine. In the saved Tasks 3–4 run, the final baseline fits and the three MLP runs took about 3.6 minutes combined, excluding the baseline search and data preparation.

## Run order

Run all three parts in **one Python session**. In Colab, make a working copy of the Tasks 1–2 notebook and append the cells from Tasks 3–4 and then Tasks 5–6 to that copy. The later parts use variables already in memory. A separate Colab tab opens a separate session.

1. Start at **Assignment 1** in Tasks 1–2. Run the cells in order. The final cell creates `split_manifest.csv` in the working directory with one row ID and split name per cleaned flow.
2. Run Tasks 3–4. This fits the baselines, trains the MLP, and writes saved model files and training results to `models_34/`.
3. Run Tasks 5–6. This produces the model comparison, confusion matrix, per-attack recall, error examples, and the clean-versus-leaky comparison.

The split seed is `42`, and the MLP seeds are `42`, `43`, and `44`. Row IDs depend on the order in which the CSVs are combined. For a reproducible rerun, use a fixed file order before concatenation and keep the manifest from that run with its notebook outputs.

## Evaluation

- Clean pipeline. Drop duplicate columns and `Destination Port`, resolve duplicates before splitting, and stratify 70% train, 15% validation, and 15% test by original label. Fit median imputation, constant-feature filtering, and scaling on the training data. The overlap check compares feature-row hashes for each pair of splits.
- Model selection. Compare models by validation average precision, reported as PR-AUC. Choose one threshold per model by maximizing validation F1 and apply it unchanged to test scores.
- Leakage experiment. Keep duplicate rows and fit preprocessing to all rows before the split. Count exact test copies in training using both features and original labels. Use this experiment to illustrate leakage.

## Saved outputs in this snapshot

| Notebook | What its saved output shows |
| --- | --- |
| Tasks 1-2 | 2,830,743 raw flows and 78 input features. After cleaning, the test split has 329,875 flows. The overlap check prints `[0, 0, 0]` before and after preprocessing. |
| Tasks 3-4 | The MLP has 6,593 trainable parameters. Its mean validation average precision across three seeds is 0.9983335 with a sample standard deviation of 0.0000902. |
| Tasks 5-6 | The saved clean test table has 310,154 flows and gives HistGradientBoosting a PR-AUC of 0.999336. The saved naive split contains 96,075 exact test copies in training out of 397,922 test rows (24.14%). |

The saved Tasks 5-6 outputs use a different split size from the saved Tasks 1-4 outputs. For a single end-to-end result, run all parts in one session and use the metrics, screenshots, and manifest produced by that run.
