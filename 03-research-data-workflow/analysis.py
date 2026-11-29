import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("service_feedback_synthetic.csv")
print("Shape:",df.shape)
print("Missing values:\n",df.isna().sum())
print("Duplicate IDs:",df.record_id.duplicated().sum())
summary=df.groupby("service").agg(records=("record_id","count"),avg_rating=("satisfaction_rating","mean"),avg_wait_days=("wait_days","mean"),resolution_rate=("resolved","mean")).round(2)
print(summary);summary.to_csv("service_summary.csv")
summary["avg_rating"].sort_values().plot(kind="barh",title="Average Satisfaction — Synthetic Sample")
plt.xlabel("Average rating (1–5)");plt.tight_layout();plt.savefig("satisfaction_by_service.png",dpi=150)
