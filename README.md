# Income Recovery Lab

Compare median filling with iterative imputation for missing numeric customer income.

## Live Streamlit app

[Open Income Recovery Lab](https://income-recovery-lab-pvunuhdrcuqryfv2djrebz.streamlit.app/)

## Overview

Iterative imputation estimates a missing value from the other selected numeric predictors. The comparison makes the difference from a simple median baseline visible.

## Features

- Upload a CSV or use the bundled sample.
- Choose an income field and numeric predictors.
- Compare median and iterative imputations for missing values.
- Review and download the imputation report.

## Method

Median imputation and scikit-learn IterativeImputer (MICE-style chained estimates).

## Flow diagram

```mermaid
flowchart TD
  A[Upload CSV or use sample] --> B[Choose income target and predictors]
  B --> C[Calculate median and iterative estimates]
  C --> D[Compare values for missing rows]
  D --> E[Review or download report]
```

**In simple English:** Follow the arrows from the CSV input through the analysis to the report or visualization.

## Concepts and tools in simple English

- **Imputation:** filling an empty value using information from the dataset.
- **Median:** the middle value; a simple baseline for filling missing numbers.
- **Iterative imputation:** estimate a missing column from the other selected columns, then repeat the estimates.

- **Python:** the programming language used for the app and analysis.
- **Streamlit:** turns Python code into an interactive web page.
- **Pandas:** reads CSV files and works with rows and columns.
- **NumPy:** supports numeric calculations.
- **Matplotlib and Seaborn:** create charts where the project needs them.

## Dataset and input requirements

`retail_customer_orders.csv` contains 1,200 **synthetic** retail-order records created for learning; it is not real customer data. The app loads the copy in this project folder when no upload is provided.

At least two numeric columns are needed for iterative imputation: one target and one or more predictors.

Sample columns: `CustomerAge`, `AnnualIncome`, `ItemsCount`, `DiscountRate`, `DeliveryDays`, `City`, `OrderChannel`, `ProductCategory`, `Membership`, and `OrderValue`.

## Technology

Python, Streamlit, Pandas, NumPy, Matplotlib, Seaborn, and scikit-learn

## Run locally

Python 3.10 or later is recommended.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

On macOS or Linux, activate the environment with `source .venv/bin/activate` instead of the PowerShell activation command. Streamlit prints the local URL when the app starts.

Open `app.ipynb` in VS Code or Jupyter for the project guide, sample data, data preview, and code arranged in setup, input, and analysis cells. Use `app.py` as the runnable Streamlit entry point.

## Repository contents

```text
.
|-- app.py
|-- app.ipynb
|-- retail_customer_orders.csv
|-- requirements.txt
|-- README.md
`-- .gitignore
```

## Interpretation and limitations

Imputed values are estimates, not observed facts. Iterative imputation can be slower and depends on useful relationships among the selected numeric columns.

This is an educational example. Review data quality and domain context before using results to make decisions.
