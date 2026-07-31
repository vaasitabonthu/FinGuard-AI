# FinGuard AI

An end-to-end fraud operations and analytics application built with Streamlit. FinGuard AI helps analysts prioritise suspicious transactions, review model signals, document decisions, score files in batches, and understand model outputs with SHAP.

> **Portfolio project:** This application uses the anonymised Credit Card Fraud Detection dataset and is intended for demonstration and learningâ€”not production fraud decisions.

## Live demo

Try the deployed application: [FinGuard AI on Streamlit Community Cloud](https://finguard-ai-62pppq8ketkgzfdwoiyzzc.streamlit.app)

## Highlights

- **Fraud operations command centre** with a priority queue, potential exposure, and team signals.
- **Alert triage workflow** that combines a model risk score with review prompts and a session-based decision log.
- **Individual prediction** for inspecting a dataset transaction.
- **Batch screening** to score an uploaded CSV and download a prioritised worklist.
- **Data analysis and model comparison** across Logistic Regression, Decision Tree, Random Forest, XGBoost, and LightGBM.
- **SHAP explainability** for local feature contributions and global feature behaviour.

## App workflow

1. Open the **Command Centre** to find priority alerts.
2. Use **Alert Triage** to investigate a transaction, record checks, and save a disposition.
3. Use **Batch Prediction** to screen incoming transaction files and download review results.
4. Use **SHAP Explainability** to understand why the model assigned a fraud risk score.

## Project structure

```text
Finance-Fraud-Detection/
â”œâ”€â”€ app.py                         # Streamlit landing page
â”œâ”€â”€ pages/                         # Dashboard, triage, analysis, and SHAP pages
â”œâ”€â”€ datasets/creditcard.csv        # Anonymised source dataset
â”œâ”€â”€ models/
â”‚   â”œâ”€â”€ best_model.pkl             # Best trained model
â”‚   â”œâ”€â”€ model_comparison.csv       # Evaluation results
â”‚   â””â”€â”€ train_models.py            # Training script
â”œâ”€â”€ reports/images/                # Model evaluation visuals
â””â”€â”€ .streamlit/config.toml         # Light UI theme
```

## Installation

### Prerequisites

- Python 3.10 or later
- `pip`

### Set up the project

```bash
git clone <your-repository-url>
cd Finance-Fraud-Detection

python -m venv venv
```

Activate the virtual environment:

```bash
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate
```

Install dependencies:

```bash
pip install streamlit pandas numpy scikit-learn joblib matplotlib shap plotly xgboost lightgbm
```

## Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, normally `http://localhost:8501`.

## Model performance

The experiments are ranked by F1 score, a more meaningful metric than accuracy for this highly imbalanced dataset.

| Model | Precision | Recall | F1 score | ROC-AUC |
| --- | ---: | ---: | ---: | ---: |
| Random Forest | 0.901 | 0.768 | **0.830** | 0.963 |
| XGBoost | 0.809 | 0.800 | 0.804 | 0.957 |
| LightGBM | 0.691 | 0.800 | 0.741 | **0.965** |
| Decision Tree | 0.477 | 0.747 | 0.582 | 0.873 |
| Logistic Regression | 0.119 | 0.853 | 0.210 | 0.960 |

## Dataset

The project uses the [Credit Card Fraud Detection dataset on Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud). It contains anonymised PCA-transformed features (`V1`â€“`V28`), transaction time, amount, and a binary `Class` label.

- Transactions: 284,807
- Confirmed fraud cases: 492
- Fraud rate: approximately 0.17%

## Retraining models

The saved model is already included. To rerun the supplied training experiment, run the script from the `models` directory:

```bash
cd models
python train_models.py
```

This refreshes `best_model.pkl` and `model_comparison.csv` using the stored train/test split files.

## Important limitations

- The data is anonymised, so there is no customer, merchant, device, or location context.
- The UIâ€™s case decisions are stored only for the current browser session.
- A fraud score is decision support, not an automatic approval/decline decision.
- Production use requires secure data handling, monitoring, bias testing, threshold calibration, alert audit trails, and human-review controls.

## Resume-ready project description

> Built **FinGuard AI**, a Streamlit-based fraud operations platform that scores credit-card transactions, prioritises analyst alert queues, supports batch screening, and explains model decisions with SHAP. Evaluated Logistic Regression, Decision Tree, Random Forest, XGBoost, and LightGBM models on a highly imbalanced fraud dataset.

## Technology stack

Python Â· Streamlit Â· Pandas Â· NumPy Â· Scikit-learn Â· XGBoost Â· LightGBM Â· SHAP Â· Matplotlib Â· Plotly

