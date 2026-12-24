# Operation Night Shift · DLC Assignment 2

Team AAA · Sherubayeva Alina, Adiyana Marat, Ashirova Alina  
Repository: https://github.com/AAA-2211/Robust-Detectors

This package covers offline URL scoring and HDFS anomaly detection. Inputs are strings only. Never open dataset URLs. Part 1.4 is a partial benign diagnostic. All ten .example strings have benign intent and there is no phishing evasion set. Do not treat this file as a completed adversarial evaluation.

## Team responsibilities

| Part | Scope | Team member |
| --- | --- | --- |
| 1 | URL classification and CNN evaluation | Adiyana Marat |
| 2 | HDFS event sequences and GRU evaluation | Alina Ashirova |
| 3 | Prediction tool, forecast and SOC handover | Alina Sherubayeva |

The project is uploaded from one account. The table describes team responsibilities.

## Reproduce

Open a terminal in this folder. The recorded run used 64-bit Python 3.12.10 on CPU and torch 2.15.0+cpu. Use an environment with the versions in requirements.txt and a Python notebook frontend. For Windows:

    py -3.12 -m venv .venv
    .venv\Scripts\python.exe -m pip install -r requirements.txt
    .venv\Scripts\python.exe -m pip install jupyterlab
    .venv\Scripts\python.exe -m jupyter lab

Select the same Python environment for each notebook. Put these four unpacked files immediately inside data/ or set A2_DATA to that directory:

* UCI PhiUSIIL (dataset 967) — PhiUSIIL_Phishing_URL_Dataset.csv
* Loghub HDFS_v1, preprocessed/ — Event_traces.csv, anomaly_label.csv, HDFS.log_templates.csv

Use the original file order. Do not commit datasets, case packs or live examples. Do not load untrusted checkpoints. Run the three notebooks in this folder, each in a fresh kernel:

1. part1_phishing.ipynb — domain splits, TF-IDF, format check, CNN and benign checks.
2. part2_logs.ipynb — 150,000 blocks, counts, GRU, order test and block examples.
3. part3_handover.ipynb — CSV scoring, workload and two safe live demonstrations.

Seed 42 throughout. Both neural networks use CPU. A local Python cell runner executed the notebooks and recorded their output. Training rewrites results and checkpoints. Use the supplied checkpoints for the defence. The URL manifest stores original zero-based row IDs, the HDFS manifest stores block IDs. Both are compressed CSV files under results/. Test AP is sklearn average precision. Thresholds maximize validation F1. The four models include preprocessing information and thresholds. The .joblib tuples are vectorizer, estimator and threshold. The .pt dictionaries contain weights, vocabulary, L and threshold. models.py and setup_run.py contain the model and data functions. charts.py generates the saved plots.

## Offline scoring

Use the Python interpreter from the same environment. The input must have a header named url or events. Separate event IDs with spaces. The original columns are preserved, then score and alert are appended. Score is not a calibrated risk probability.

    python predict.py redteam_urls.csv results/url_scores.csv
    python predict.py results/blocks20.csv results/log_scores.csv

For 3 random held-out blocks, supply data/Event_traces.csv. The stored manifest fixes the eligible test pool. These commands do not retrain.

    python live.py
    python predict.py live_blocks.csv live_blocks_out.csv

For the complete live exercise, run python defence.py and paste five URLs one at a time. The helper invokes predict.py, samples three random test blocks and prompts for one edited URL. For an instructor CSV, use python predict.py input.csv output.csv instead. Keep instructor files outside the submission.

## Interpreting the outputs

The saved 20 examples are the required demonstration subset. Their scores are not an estimate of test AP. The forecast assumes the test class mixture and one URL per email. Results change with prevalence, drift and threshold. Part 1.4 requires further instructor-approved work. The report records AI assistance and references the project commits in Appendix B.

