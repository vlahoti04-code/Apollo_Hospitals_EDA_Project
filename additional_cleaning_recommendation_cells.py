# ==============================================================================
# 1. UPDATED WHITESPACE CLEANING CELL (Fixes Python 3.14 'str' dtype handling)
# ==============================================================================
for col in Appointment_Df.select_dtypes(include=["object", "string"]).columns:
    Appointment_Df[col] = Appointment_Df[col].str.strip()

for col in Doctor_Df.select_dtypes(include=["object", "string"]).columns:
    Doctor_Df[col] = Doctor_Df[col].str.strip()


# ==============================================================================
# 2. WAIT TIME VS. PATIENT SATISFACTION & DOCTOR RATING ANALYSIS
# ==============================================================================
wait_corr = completed_df["wait_time_minutes"].corr(completed_df["patient_satisfaction_score"])
print(f"Correlation between Wait Time and Patient Satisfaction: {wait_corr:.4f}")

completed_df["wait_group"] = pd.cut(
    completed_df["wait_time_minutes"],
    bins=[-1, 5, 15, 30, 90],
    labels=["0-5 min", "6-15 min", "16-30 min", "30+ min"]
)

wait_sat_summary = completed_df.groupby("wait_group", observed=False).agg(
    avg_satisfaction=("patient_satisfaction_score", "mean"),
    total_visits=("appointment_id", "count")
).reset_index()

print(wait_sat_summary)

plt.figure(figsize=(8, 5))
sns.barplot(data=wait_sat_summary, x="wait_group", y="avg_satisfaction", color="#2A9D8F")
plt.title("Average Patient Satisfaction by Waiting Time", fontsize=14)
plt.xlabel("Waiting Time Group", fontsize=12)
plt.ylabel("Average Satisfaction Score (out of 5)", fontsize=12)
plt.ylim(0, 5)
plt.tight_layout()
plt.show()


# ==============================================================================
# 3. INSURANCE COVERAGE VS. NON-INSURED OUT-OF-POCKET COMPARISON
# ==============================================================================
coverage_summary = completed_df.groupby("insurance_coverage").agg(
    total_appointments=("appointment_id", "count"),
    avg_fee_charged=("actual_fee_charged", "mean"),
    avg_insurance_covered=("insurance_covered_amount", "mean"),
    avg_out_of_pocket=("patient_out_of_pocket", "mean")
).reset_index()

print(coverage_summary)