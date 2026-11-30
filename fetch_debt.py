import requests
import pandas as pd

# 1. Call the API
url = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny"
params = {"sort": "-record_date", "page[size]": 30}   # newest first, 30 records

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()          # stops with an error if the call failed

# 2. JSON -> DataFrame
records = response.json()["data"]
df = pd.DataFrame(records)

# 3. Clean: keep two columns, fix the data types
df = df[["record_date", "tot_pub_debt_out_amt"]]
df["record_date"] = pd.to_datetime(df["record_date"])
df["total_debt_trillions"] = df["tot_pub_debt_out_amt"].astype(float) / 1e12

# 4. A new metric: change since the previous record, in billions
df["change_billions"] = df["total_debt_trillions"].diff(-1) * 1000

# 5. Show and save
print(df[["record_date", "total_debt_trillions", "change_billions"]].round(2))
df.to_csv("debt_to_penny.csv", index=False)
print("Saved debt_to_penny.csv")