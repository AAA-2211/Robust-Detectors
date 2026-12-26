# Operation Night Shift · Assignment 2

**Course:** Deep Learning in Cybersecurity  
**Team:** AAA  
**Group:** CS-2431

## Team Members
| Student | Contribution |
|---------|-------------|
| Adiyana Marat | Part 1: Phishing URL Detection |
| Alina Ashirova | Part 2: Log Anomaly Detection |
| Alina Sherubayeva | Part 3: Prediction Tool and SOC Handover |

## Project Overview
This project applies deep learning to two cybersecurity tasks:
phishing URL detection using a character-level CNN and log
anomaly detection using a GRU.
Both models are compared with traditional machine learning
baselines and integrated into a prediction tool.

## Datasets
- PhiUSIIL Phishing URL Dataset
- Loghub HDFS_v1

## Results
| Model | PR-AUC | F1-score |
|-------|--------|----------|
| TF-IDF + Logistic Regression | 0.999453 | 0.997636 |
| CNN | 0.999278 | 0.998311 |
| Event Counts + Logistic Regression | 0.938458 | 0.977020 |
| GRU | 0.986384 | 0.969183 |

The URL CNN selected epoch 5 (threshold 0.154509). The log GRU selected epoch 2 (threshold 0.954837). We selected weights by validation AP and thresholds by validation F1.

## Project Files
- [Part 1 – Phishing Detection](Assignment2/part1_phishing.ipynb)
- [Part 2 – Log Anomaly Detection](Assignment2/part2_logs.ipynb)
- [Part 3 – SOC Handover](Assignment2/part3_handover.ipynb)
- [Prediction Tool](Assignment2/predict.py)

## How to Run
Installation instructions, dataset placement and execution
steps are available in the [Project README](Assignment2/README.md).
