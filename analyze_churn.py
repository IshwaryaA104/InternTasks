from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "customer_churn.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
df["churn"] = df["churn"].astype(str).str.strip().str.title()
df["contract"] = df["contract"].astype(str).str.strip()
df["monthly_charges"] = pd.to_numeric(df["monthly_charges"], errors="coerce")
df["tenure_months"] = pd.to_numeric(df["tenure_months"], errors="coerce")
df = df.drop_duplicates(subset=["customer_id"])
df = df.dropna(subset=["churn", "contract", "monthly_charges", "tenure_months"])

total = len(df)
churned = int((df["churn"] == "Yes").sum())
rate = (churned / total * 100) if total else 0
contract_churn = (df.groupby("contract")["churn"]
                  .apply(lambda s: (s == "Yes").mean() * 100)
                  .sort_values(ascending=False))
avg_monthly = df.groupby("churn")["monthly_charges"].mean()

# Chart 1: churn distribution
counts = df["churn"].value_counts().reindex(["No", "Yes"], fill_value=0)
plt.figure(figsize=(6, 4))
counts.plot(kind="bar")
plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(OUT / "churn_distribution.png")
plt.close()

# Chart 2: churn rate by contract
plt.figure(figsize=(7, 4))
contract_churn.plot(kind="bar")
plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")
plt.tight_layout()
plt.savefig(OUT / "churn_by_contract.png")
plt.close()

# Chart 3: average monthly charges by churn status
plt.figure(figsize=(6, 4))
avg_monthly.reindex(["No", "Yes"]).plot(kind="bar")
plt.title("Average Monthly Charges by Churn Status")
plt.xlabel("Churn")
plt.ylabel("Average Monthly Charges")
plt.tight_layout()
plt.savefig(OUT / "monthly_charges_by_churn.png")
plt.close()

df.to_csv(OUT / "cleaned_customer_churn.csv", index=False)
report = [
    "CUSTOMER CHURN ANALYSIS REPORT",
    "------------------------------",
    f"Total customers analyzed: {total}",
    f"Customers churned: {churned}",
    f"Overall churn rate: {rate:.2f}%",
    f"Average monthly charges (stayed): {avg_monthly.get('No', float('nan')):.2f}",
    f"Average monthly charges (churned): {avg_monthly.get('Yes', float('nan')):.2f}",
    "",
    "Churn rate by contract type:",
]
for contract, value in contract_churn.items():
    report.append(f"- {contract}: {value:.2f}%")
report += [
    "",
    "Interpretation:",
    "- Compare churn rates across contract types to identify customer groups needing retention support.",
    "- Review monthly charges and tenure alongside contract type before making business decisions.",
    "- This is a small synthetic learning dataset; findings are illustrative, not representative of a real company."
]
(OUT / "analysis_report.txt").write_text("\\n".join(report), encoding="utf-8")
print("\\n".join(report))
print("\\nCharts and cleaned data saved in the outputs folder.")
