# Operation Night Shift | Deep Learning in Cybersecurity

Robust Detectors · CS-2431 · Assignment 2

- Adiyana Marat — URL classifier and domain split
- Alina Ashirova — HDFS sequences and GRU
- Alina Sherubayeva — handover, evaluation summary and live demo

Repository https://github.com/AAA-2211/Robust-Detectors/tree/assignment-2

## Score new data

Work in the Assignment2 folder of the assignment-2 branch. Open a terminal there with pandas and PyTorch available. The saved checkpoints allow offline scoring without access to the training datasets.

    python predict.py redteam_urls.csv results/urls_scored.csv
    python predict.py results/logs_test20.csv results/blocks_scored.csv

The input needs exactly one of the two columns url or events. Other columns are preserved. Write results to a new filename. An alert equals 1 at or above the validation threshold, otherwise 0. Scores are sigmoid outputs. A row in events contains space-separated IDs. Never visit or resolve URL samples.

For the live check, put the original Event_traces.csv beside predict.py. The sampler uses the test IDs in part2_logs/block_split.csv. Substitute the requested seed for 42. Without the source traces, the demo falls back to the 20 exported rows and announces this limitation.

    python predict.py live_urls.csv live_url_scores.csv
    python sample_logs.py 42
    python predict.py live_logs.csv live_log_scores.csv

## Reproduce the experiments

Use Python 3.12, install dependencies with python -m pip install -r requirements.txt and open the notebooks in a Jupyter environment using the same Python. In Colab, unpack the project before executing notebooks. For Colab, upload the repository ZIP and extract it in a fresh session, then change the working directory to the extracted Assignment2 folder before running the notebooks. The Part3_Colab.zip shortcut applies only to the standalone notebook.

1. Put PhiUSIIL_Phishing_URL_Dataset.csv beside part1_phishing.ipynb. Get it from https://archive.ics.uci.edu/dataset/967. Run Part 1 to create part1_phishing/url_split.csv, the model files, synthetic examples and URL results.
2. Put Event_traces.csv, anomaly_label.csv and HDFS.log_templates.csv in data/HDFS_v1/preprocessed/ or place HDFS_v1.zip in data/. Source https://github.com/logpai/loghub/tree/master/HDFS. Run part2_logs.ipynb. It produces the block manifest, baseline and GRU, twenty random test blocks and log results.
3. Run part3_handover.ipynb. It uses both checkpoints and their stored validation thresholds, verifies sampled outputs and writes results/forecast.csv and results/ciso.txt. The reported results describe the archived run. Retraining can alter the best epoch, thresholds and results, so keep each checkpoint with its own exports.

## Versions and provenance

The local Part 1 rerun used the versions in requirements.txt and the CPU build of PyTorch. The original Part 2 run recorded scikit-learn 1.6.1 for the count baseline. The other original Colab versions were not recorded. To load that original joblib baseline, use a separate environment with scikit-learn 1.6.1. The handover uses only the neural checkpoints. Part 2 code and saved outputs are from the submitted Part2.zip.

Random seed 42. Full training datasets and instructor case files are excluded. The report is submitted separately on Moodle. See its appendices for source commit references, executed cells and assistance disclosure.
