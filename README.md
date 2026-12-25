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
| CNN | 0.999295 | 0.998244 |
| Event Counts + Logistic Regression | 0.938458 | 0.977020 |
| GRU | 0.986614 | 0.965517 |

## Project Files
- [Part 1 – Phishing Detection](Assignment2/part1_phishing.ipynb)
- [Part 2 – Log Anomaly Detection](Assignment2/part2_logs.ipynb)
- [Part 3 – SOC Handover](Assignment2/part3_handover.ipynb)
- [Prediction Tool](Assignment2/predict.py)

## How to Run
Installation instructions, dataset placement and execution
steps are available in the [Project README](Assignment2/README.md).
