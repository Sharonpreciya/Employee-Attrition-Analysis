"""
Employee Attrition Analysis Project - Step 2: EDA, HR KPIs & Visualization Script
Aenexz Internship Mini Project
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def compute_hr_kpis(df: pd.DataFrame) -> dict:
    total = len(df)
    attrition_count = int(df["AttritionFlag"].sum())
    active_count = total - attrition_count
    return {
        "total_employees": total,
        "active_employees": active_count,
        "attrition_count": attrition_count,
        "attrition_rate_pct": round((attrition_count / total) * 100, 2),
        "retention_rate_pct": round((active_count / total) * 100, 2),
        "avg_age": round(df["Age"].mean(), 2),
        "avg_monthly_income": round(df["MonthlyIncome"].mean(), 2),
        "median_monthly_income": round(df["MonthlyIncome"].median(), 2),
        "avg_tenure_years": round(df["YearsAtCompany"].mean(), 2),
        "overtime_pct": round((df["OverTimeFlag"].mean()) * 100, 2),
        "monthly_payroll_attritioned": int(df.loc[df["AttritionFlag"] == 1, "MonthlyIncome"].sum()),
    }


def segment_attrition(df: pd.DataFrame, column: str) -> pd.DataFrame:
    summary = (
        df.groupby(column, observed=False)
        .agg(
            Total=("EmployeeNumber", "count"),
            Attrition_Yes=("AttritionFlag", "sum"),
            Avg_Monthly_Income=("MonthlyIncome", "mean"),
        )
        .reset_index()
    )
    summary["Attrition_Rate_Pct"] = (summary["Attrition_Yes"] / summary["Total"] * 100).round(2)
    return summary.sort_values("Attrition_Rate_Pct", ascending=False)


def generate_eda_charts(df: pd.DataFrame, charts_dir: Path) -> None:
    charts_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", palette="muted")

    # 1. Attrition by Job Role
    role_df = segment_attrition(df, "JobRole")
    plt.figure(figsize=(10, 5))
    sns.barplot(data=role_df, x="Attrition_Rate_Pct", y="JobRole", color="#e11d48")
    plt.title("Attrition Rate (%) by Job Role", fontsize=14, fontweight="bold")
    plt.xlabel("Attrition Rate (%)")
    plt.ylabel("Job Role")
    plt.tight_layout()
    plt.savefig(charts_dir / "attrition_by_job_role.png", dpi=150)
    plt.close()

    # 2. OverTime x Income Band
    ot_inc = (
        df.groupby(["IncomeBand", "OverTime"], observed=False)["AttritionFlag"]
        .mean()
        .mul(100)
        .reset_index(name="Attrition_Rate_Pct")
    )
    plt.figure(figsize=(9, 5))
    sns.barplot(data=ot_inc, x="IncomeBand", y="Attrition_Rate_Pct", hue="OverTime", palette=["#0ea5e9", "#e11d48"])
    plt.title("Attrition Rate (%) by Income Band & OverTime", fontsize=14, fontweight="bold")
    plt.ylabel("Attrition Rate (%)")
    plt.tight_layout()
    plt.savefig(charts_dir / "attrition_income_overtime.png", dpi=150)
    plt.close()

    # 3. Job Satisfaction & Work-Life Balance
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    js = segment_attrition(df, "JobSatisfactionLabel")
    wlb = segment_attrition(df, "WorkLifeBalanceLabel")
    sns.barplot(data=js, x="JobSatisfactionLabel", y="Attrition_Rate_Pct", ax=axes[0], color="#6366f1")
    axes[0].set_title("Attrition Rate by Job Satisfaction")
    sns.barplot(data=wlb, x="WorkLifeBalanceLabel", y="Attrition_Rate_Pct", ax=axes[1], color="#f59e0b")
    axes[1].set_title("Attrition Rate by Work-Life Balance")
    plt.tight_layout()
    plt.savefig(charts_dir / "attrition_satisfaction_wlb.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    base = Path(__file__).resolve().parent.parent
    clean_df = pd.read_csv(base / "data" / "cleaned" / "Cleaned_HR_Employee_Attrition.csv")
    kpis = compute_hr_kpis(clean_df)
    print("Key HR KPIs:", kpis)
    for col in ["Department", "JobRole", "OverTime", "MaritalStatus", "AgeGroup", "IncomeBand", "TenureBand"]:
        print(f"\n--- {col} ---")
        print(segment_attrition(clean_df, col).to_string(index=False))
    generate_eda_charts(clean_df, base / "deliverables" / "charts")

