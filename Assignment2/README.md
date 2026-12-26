# Operation Night Shift
Deep Learning in Cybersecurity · Assignment 2 · Team AAA · CS-2431

Adiyana Marat worked on URLs, Alina Ashirova on logs, and Alina Sherubayeva on the prediction tool and SOC handover.

## Run the saved models
Open a terminal inside Assignment2, the folder containing predict.py. The original CPU run used Python 3.13.18. Use a separate environment with Python 3.13 and install the recorded packages.

~~~bash
python -m pip install -r requirements.txt
python predict.py redteam_urls.csv results/urls_scored.csv
python predict.py results/logs_test20.csv results/blocks_scored.csv
~~~

The input CSV needs exactly one of the two columns, **url** or **events**. Use space-separated event IDs for a block. The script treats each URL as text. It preserves the rows and adds score and alert. The examples produced 10 URL alerts and no alerts on 20 normal blocks. No training data is needed for this check.

## Reproduce the experiments
Use a separate copy for training because a new run overwrites the exported models. Run the notebooks in the same working directory in the order below. The original Colab run was split into three files with its execution counters preserved. Tables are saved as text and plots as PNG. Cell [31] is a Colab download step. In local Jupyter, skip it.

1. **part1_phishing.ipynb** reads PhiUSIIL_Phishing_URL_Dataset.csv in the project root. If missing, it downloads the UCI 967 archive. It writes the URL split, model files and scores.
2. **part2_logs.ipynb** reads Event_traces.csv, anomaly_label.csv and HDFS.log_templates.csv in data/HDFS_v1/preprocessed/. Alternatively put HDFS_v1.zip in data/ or set HDFS_DATA_DIR. This notebook writes the block split, GRU and count baseline.
3. **part3_handover.ipynb** uses both exports. Cell [33] lists the Colab workspace. Cell [34] gets the two scripts from revision 85c58a9. For offline work, follow the import note in the notebook. Training is optional for this step.

## Check the run
The included weights are from the Colab run used in the PDF. The weights and the three executed notebooks match the Moodle export. The CNN selected epoch 5 and threshold 0.154509. The GRU selected epoch 2 and threshold 0.954837. The full thresholds are stored in the model files. Both logistic regression baselines are in checkpoints. The two split manifests contain row or block IDs. The results directory contains the predictions, test metrics, workload estimates and CISO brief.

- [PhiUSIIL dataset](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset)
- [HDFS v1](https://zenodo.org/records/8196385)
- [Team repository](https://github.com/AAA-2211/Robust-Detectors/tree/assignment-2/Assignment2)

## Optional live check
Run **python live.py --seed 42** to draw three blocks. Use a different seed for a fresh sample. For a draw from all 22,500 test blocks, make Event_traces.csv available in the preprocessed data directory or the working directory. Without it, the helper explicitly uses only the 20 saved examples for a demo. Run **python predict.py live_blocks.csv live_blocks_out.csv** to score the selected rows. The interactive helper **python defence.py** also accepts five URL strings.
