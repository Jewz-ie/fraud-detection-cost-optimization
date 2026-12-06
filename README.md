# Cost-Sensitive Fraud Detection Pipeline

*Note: This project uses the open-source Kaggle Credit Card Fraud Detection benchmark dataset (284,807 anonymized/simulated transactions) to evaluate cost-optimal fraud thresholding.*

**Business Question:** Where should the fraud alert threshold sit so total financial cost to the bank is lowest?

![Cost vs Threshold Hero Chart](images/03_cost_vs_threshold_hero.png)

---

## Why Accuracy Lies in Fraud Detection
In this dataset, only **0.172%** of transactions are fraudulent. A naive model that predicts "No Fraud" on every single transaction achieves **99.83% accuracy** while catching **0% of fraud**. Instead of optimizing for misleading accuracy scores, this project evaluates models using **Precision-Recall curves** and **expected dollar loss**.

---

## Methodology & Cost Optimization
1. **Stratified Split:** Split the dataset 80/20 using stratification to preserve the exact 0.172% fraud ratio in both training and testing sets.
2. **Model Training:** Trained a Logistic Regression baseline alongside a Random Forest classifier (`max_depth=10`) to output calibrated fraud probabilities rather than rigid yes/no labels.
3. **Financial Cost Simulation:** Instead of using the default `0.50` probability cutoff, thresholds from `0.01` to `0.99` were simulated using two business cost rules:
   * **Missed Fraud (False Negative):** Costs the full dollar amount of the fraudulent transaction.
   * **False Alarm (False Positive):** Costs a fixed **$10 manual review fee**.

### Model Evaluation & Business Trade-Offs
| Precision-Recall Curve | Business Confusion Matrix |
| :---: | :---: |
| ![Precision Recall Curve](images/02_precision_recall_curve.png) | ![Confusion Matrix](images/04_confusion_matrix.png) |

---

## Production Pipeline & Fraud-Ops View
Once the optimal threshold (**0.29**) was identified, it was integrated into a serverless scoring workflow:
* **Scoring & Alert Storage:** Incoming transactions are scored via **AWS Lambda**. Any transaction with a fraud probability at or above **0.29** is flagged and written to **Neon PostgreSQL**.
* **Operations Dashboard:** A **Streamlit** Fraud-Ops interface queries flagged alerts from the database so analysts can review high-risk transactions in real time.

![Pipeline Architecture](images/01_architecture_diagram.png)

### Live Ops & Database Verification
| Streamlit Fraud-Ops Dashboard | Neon PostgreSQL Alert Record |
| :---: | :---: |
| ![Streamlit Dashboard](images/05_fraud_ops_dashboard.png) | ![Database Record](images/06_database_record.png) |

---

## Limitations (What This Model Can't Tell You)
* **Static Review Fee:** Assumes every false alert costs a flat $10 to review; in live banking operations, customer friction and temporary card-block churn add indirect costs.
* **Delayed Ground Truth:** Real-world fraud labels often arrive weeks later via customer chargebacks, meaning models require scheduled retraining to handle evolving fraud patterns (concept drift).
* **Anonymized Features:** Because the dataset uses PCA-transformed features (`V1`–`V28`), human-readable merchant or location rules cannot be built directly on raw attributes.

---

## Result
At threshold **0.29** the model catches **99.5%** of fraud value with **0.6** false alerts per 1,000 transactions, cutting simulated losses by **95.8%** versus no model.
