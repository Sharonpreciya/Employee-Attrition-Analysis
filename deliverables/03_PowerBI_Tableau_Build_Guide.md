# Power BI & Tableau Interactive Dashboard Build Guide

In addition to the standalone offline Interactive Dashboard (`03_Interactive_Dashboard.html`), you can build or customize a native **Power BI Desktop (`.pbix`)** or **Tableau** workbook in under 5 minutes using our pre-cleaned dataset:

**Data Source:** `data/cleaned/Cleaned_HR_Employee_Attrition.csv` (`1,470` rows × `48` BI-ready columns with pre-decoded labels & analysis bands).

---

## Option A: Power BI Desktop Setup (Recommended)

### 1. Load Data
1. Open **Microsoft Power BI Desktop**.
2. Click **Get Data → Text/CSV**.
3. Select `data/cleaned/Cleaned_HR_Employee_Attrition.csv` and click **Load**.
4. Verify `AttritionFlag` and `OverTimeFlag` are Whole Number (`0` or `1`), and `MonthlyIncome` is Currency/Whole Number.

### 2. Create Core DAX Measures
Right-click the table → **New Measure** and paste the following DAX formulas:

```dax
Total Employees = COUNT(Cleaned_HR_Employee_Attrition[EmployeeNumber])

Attrition Count = SUM(Cleaned_HR_Employee_Attrition[AttritionFlag])

Active Employees = [Total Employees] - [Attrition Count]

Attrition Rate % = DIVIDE([Attrition Count], [Total Employees], 0)

Retention Rate % = 1 - [Attrition Rate %]

Avg Monthly Income = AVERAGE(Cleaned_HR_Employee_Attrition[MonthlyIncome])

Avg Tenure (Years) = AVERAGE(Cleaned_HR_Employee_Attrition[YearsAtCompany])

Overtime Employees = SUM(Cleaned_HR_Employee_Attrition[OverTimeFlag])

Overtime % = DIVIDE([Overtime Employees], [Total Employees], 0)

Lost Monthly Payroll =
CALCULATE(
    SUM(Cleaned_HR_Employee_Attrition[MonthlyIncome]),
    Cleaned_HR_Employee_Attrition[Attrition] = "Yes"
)
```
*(Format `Attrition Rate %`, `Retention Rate %`, and `Overtime %` as Percentage with 2 decimals; `Avg Monthly Income` and `Lost Monthly Payroll` as Currency `$`.)*

### 3. Recommended 4-Section Dashboard Layout
- **Top Slicer Bar:** Slicers for `Department`, `OverTime`, `Gender`, `JobLevelLabel`, and `MaritalStatus`.
- **KPI Card Row:** 5 Cards displaying `[Total Employees]`, `[Attrition Count]`, `[Attrition Rate %]`, `[Avg Monthly Income]`, and `[Avg Tenure (Years)]`.
- **Visual 1 (Clustered Bar Chart):** `JobRole` (Y-axis) vs `[Attrition Rate %]` (X-axis) with data labels ON, sorted descending.
- **Visual 2 (Clustered Column Chart):** `IncomeBand` (X-axis) vs `[Attrition Rate %]` (Y-axis), Legend = `OverTime`.
- **Visual 3 (Donut / Stacked Bar):** `Department` vs `[Attrition Count]` & `[Attrition Rate %]`.
- **Visual 4 (Matrix / Heatmap):** Rows = `JobSatisfactionLabel`, Columns = `WorkLifeBalanceLabel`, Values = `[Attrition Rate %]` with conditional background formatting (Red = High, Green = Low).
- **Visual 5 (Line / Column Chart):** `AgeGroup` and `TenureBand` vs `[Attrition Rate %]`.

---

## Option B: Tableau Setup
1. Open **Tableau Public / Desktop** → **Connect → Text File** → select `Cleaned_HR_Employee_Attrition.csv`.
2. Create Calculated Fields:
   - `Attrition Rate`: `SUM([AttritionFlag]) / COUNT([EmployeeNumber])` (Default Properties → Number Format → Percentage).
   - `Active Count`: `COUNT([EmployeeNumber]) - SUM([AttritionFlag])`.
3. Build sheets for **Job Role Attrition**, **Income Band × OverTime**, **Satisfaction & Work-Life Balance**, and **Tenure/Age Trends**, then combine on a **1440×900 Dashboard** with **Use as Filter** enabled on Department and OverTime.

