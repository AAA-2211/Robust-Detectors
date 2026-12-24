# Operation Night Shift | Assignment 2

## Part 3. SOC handover

This branch currently contains the handover code. Parts 1 and 2 are in progress. The saved outputs in the handover notebook illustrate an earlier trial and must be regenerated with the team checkpoints before submission.

| Part | Team member | Scope |
| --- | --- | --- |
| 1 | Adiyana Marat | URL classification |
| 2 | Alina Ashirova | HDFS anomaly detection |
| 3 | Alina Sherubayeva | Prediction tool, forecast and live demo |

## Inputs needed before running Part 3

Run from the Assignment2 directory. Install the packages in requirements.txt in a Python 3.12 environment and open part3_handover.ipynb with a Jupyter frontend.

* Part 1 supplies checkpoints/cnn.pt, redteam_urls.csv and results/url_metrics.json (CNN).
* Part 2 supplies checkpoints/gru.pt, results/log_metrics.json (GRU) and results/l_manifest.csv.gz with BlockId and split columns. Test rows use the value test.
* Keep Event_traces.csv in data/ or set A2_DATA to its directory. Keep raw datasets and the instructor case pack outside Git.
* The predictor expects each .pt file to contain weights, vocab, L and threshold. Each metrics entry needs AP, recall, FPR, TN, FP, FN and TP. Check model definitions and file formats together before integration.

## Offline scoring

Treat every URL as text. Run these commands after the inputs are ready.

    python predict.py redteam_urls.csv results/url_scores.csv
    python live.py
    python predict.py live_blocks.csv live_blocks_out.csv

A CSV must contain either url or events. The program adds score and alert. The live helper draws three held-out blocks. Run python defence.py for the interactive demo.

Re-run the notebook after integration to generate the 20-block sample, scored outputs and forecast. Verify that the validation thresholds match the final models before updating the report.
