# customer-churn-revenue-risk
Which customers are likely to stop buying, and how much past spend do they represent?

**Live demo:** https://customer-churn-revenue-risk-7gnrdhrwwabauf3py8q7zq.streamlit.app

## Data

[UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) (CC BY 4.0): 1,067,371 transaction rows from a UK online retailer, December 2009 to December 2011.

## Cleaning

- Removed duplicate rows and rows without a customer ID (churn can't be measured for an unknown customer)
- Kept product stock codes only, and removed zero or negative prices
- Separated returns so they could be subtracted from revenue

Result: 776,577 sales rows, 17,586 return rows and 5,852 customers.

## Key findings

- The UK produces 83.5% of net revenue
- 27.6% of customers bought only once
- The top 20% of customers generate 76.9% of revenue
- Half of repeat purchases happen within 32 days, and 90% within 148 days

## Method

- **Churn:** no purchase in the 90 days after the cutoff date
- **Features:** recency, frequency, spend, product variety, tenure, average order value and returns, using only data before the cutoff
- **Validation:** train on an earlier period, test on a later one

## Version 1: model comparison

| Model | Cross-validation AUC |
|---|---|
| Logistic Regression | 0.799 |
| Random Forest | 0.805 |
| Gradient Boosting | 0.806 |

Gradient Boosting scored 0.763 on the test period, against 0.707 for a recency-only baseline. The three models performed almost equally.

## Version 2: same-season training

Version 1 overestimated churn (63.7% predicted, 49.2% actual). I suspected seasonality, so I retrained on the same season one year earlier, using 284 days of history for both periods.

| Test measure | Predicted | Actual |
|---|---|---|
| Churn rate | 43.3% | 43.0% |
| Past spend of churners | £1.07M | £0.90M |

Test AUC was 0.743. Of 37 customers flagged as high-value and high-risk, 64.9% churned. The demo app uses this version.

## Limitations

- Version 2 was tried after seeing the Version 1 test results, so its test score may be optimistic
- The versions use different history lengths and customer groups, so they are not an exact comparison
- Spend at risk is still overstated by about 19%, and is based on past spend, not a revenue forecast
- Results mostly reflect UK customers of one retailer

## Run it locally

    pip install -r requirements.txt
    streamlit run app.py

## Tools
Python, pandas, scikit-learn, Matplotlib, Streamlit

Python, pandas, scikit-learn, Matplotlib, Streamlit

