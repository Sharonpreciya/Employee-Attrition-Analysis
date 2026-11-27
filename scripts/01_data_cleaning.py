"""
Employee Attrition Analysis Project - Step 1: Data Cleaning & Feature Engineering
Aenexz Internship Mini Project
"""

from pathlib import Path
import pandas as pd
import numpy as np


def run_data_cleaning(raw_path: Path, output_path: Path) -> pd.DataFrame:
    df = pd.read_csv(raw_path)
    print(f"Loaded raw dataset: {df.shape[0]} rows x {df.shape[1]} columns")

    # 1. Missing values & duplicate check
    missing_total = int(df.isna().sum().sum())
    dup_rows = int(df.duplicated().sum())
    dup_ids = int(df["EmployeeNumber"].duplicated().sum())
    print(f"Missing values: {missing_total} | Duplicate rows: {dup_rows} | Duplicate IDs: {dup_ids}")

    # 2. Drop zero-variance / constant columns
    constant_cols = [col for col in df.columns if df[col].nunique() <= 1]
    print(f"Dropping zero-variance columns: {constant_cols}")
    df = df.drop(columns=constant_cols)

    # 3. Logical consistency checks
    assert (df["YearsAtCompany"] <= df["TotalWorkingYears"]).all(), "Tenure exceeds total working years"
    assert (df["YearsInCurrentRole"] <= df["YearsAtCompany"]).all(), "Role tenure exceeds company tenure"
    assert (df["YearsWithCurrManager"] <= df["YearsAtCompany"]).all(), "Manager tenure exceeds company tenure"
    assert (df["YearsSinceLastPromotion"] <= df["YearsAtCompany"]).all(), "Promo wait exceeds company tenure"
    assert ((df["Age"] - df["TotalWorkingYears"]) >= 14).all(), "Unrealistic working start age"

    # 4. Decode ordinal survey & level columns for BI reporting
    sat_map = {1: "Low", 2: "Medium", 3: "High", 4: "Very High"}
    edu_map = {1: "Below College", 2: "College", 3: "Bachelor", 4: "Master", 5: "Doctor"}
    wlb_map = {1: "Bad", 2: "Good", 3: "Better", 4: "Best"}
    perf_map = {1: "Low", 2: "Good", 3: "Excellent", 4: "Outstanding"}
    stock_map = {0: "None", 1: "Low", 2: "Medium", 3: "High"}
    lvl_map = {1: "Entry Level", 2: "Junior/Mid", 3: "Senior", 4: "Manager/Lead", 5: "Executive"}

    df["AttritionFlag"] = (df["Attrition"] == "Yes").astype(int)
    df["OverTimeFlag"] = (df["OverTime"] == "Yes").astype(int)
    df["EducationLabel"] = df["Education"].map(edu_map)
    df["JobLevelLabel"] = df["JobLevel"].map(lvl_map)
    df["EnvironmentSatisfactionLabel"] = df["EnvironmentSatisfaction"].map(sat_map)
    df["JobInvolvementLabel"] = df["JobInvolvement"].map(sat_map)
    df["JobSatisfactionLabel"] = df["JobSatisfaction"].map(sat_map)
    df["RelationshipSatisfactionLabel"] = df["RelationshipSatisfaction"].map(sat_map)
    df["WorkLifeBalanceLabel"] = df["WorkLifeBalance"].map(wlb_map)
    df["PerformanceLabel"] = df["PerformanceRating"].map(perf_map)
    df["StockOptionLabel"] = df["StockOptionLevel"].map(stock_map)

    # 5. Segmentation bands for EDA & Interactive Dashboard
    df["AgeGroup"] = pd.cut(
        df["Age"], bins=[17, 25, 35, 45, 55, 100], labels=["18-25", "26-35", "36-45", "46-55", "56+"]
    )
    df["IncomeBand"] = pd.cut(
        df["MonthlyIncome"],
        bins=[0, 2999, 5999, 9999, 14999, 100000],
        labels=["< $3k", "$3k-$6k", "$6k-$10k", "$10k-$15k", "$15k+"],
    )
    df["TenureBand"] = pd.cut(
        df["YearsAtCompany"],
        bins=[-1, 1, 3, 5, 10, 100],
        labels=["0-1 yrs", "2-3 yrs", "4-5 yrs", "6-10 yrs", "11+ yrs"],
    )
    df["DistanceBand"] = pd.cut(
        df["DistanceFromHome"], bins=[0, 5, 10, 20, 100], labels=["1-5 km", "6-10 km", "11-20 km", "21+ km"]
    )
    df["PromotionWaitBand"] = pd.cut(
        df["YearsSinceLastPromotion"], bins=[-1, 0, 2, 5, 100], labels=["0 yrs", "1-2 yrs", "3-5 yrs", "6+ yrs"]
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Saved cleaned dataset: {df.shape[0]} rows x {df.shape[1]} columns -> {output_path}")
    return df


if __name__ == "__main__":
    base = Path(__file__).resolve().parent.parent
    run_data_cleaning(
        base / "data" / "raw" / "WA_Fn-UseC_-HR-Employee-Attrition.csv",
        base / "data" / "cleaned" / "Cleaned_HR_Employee_Attrition.csv",
    )

