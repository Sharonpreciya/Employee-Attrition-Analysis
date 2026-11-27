# Data Cleaning & Data Dictionary Report
**Project:** Employee Attrition Analysis Project (Aenexz Internship Mini Project)  
**Raw Dataset:** `WA_Fn-UseC_-HR-Employee-Attrition.csv` (`1,470` rows × `35` columns)  
**Cleaned Dataset:** `Cleaned_HR_Employee_Attrition.csv` (`1,470` rows × `48` columns)

---

## 1. Executive Summary of Data Audit
A comprehensive quality audit was performed on the HR Employee Attrition dataset (`1,470` employee records). The dataset contains **zero missing/null values** and **zero duplicate records**, making it structurally complete. However, **three zero-variance constant columns** (`EmployeeCount`, `Over18`, `StandardHours`) carried no analytical signal and were removed, while **nine integer-encoded ordinal columns** were decoded into human-readable labels and **five analytical segmentation bands** were engineered for exploratory analysis and BI dashboarding.

| Quality Dimension | Finding | Action Taken |
|---|---|---|
| **Row Count** | 1,470 employee records | All 1,470 records retained |
| **Missing / Null / Blank Values** | 0 missing cells across all 35 columns | No imputation required |
| **Duplicate Rows & Primary Keys** | 0 full-row duplicates; 1,470 unique `EmployeeNumber`s | Integrity verified |
| **Zero-Variance Constant Columns** | 3 columns (`EmployeeCount=1`, `Over18=Y`, `StandardHours=80`) | **Dropped** (35 → 32 base columns) |
| **Logical Consistency Violations** | 0 violations across 5 cross-field rules | Verified |
| **Encoded Ordinal Survey Columns** | 9 columns stored as integers (`1–4`, `1–5`, `0–3`) | Retained numeric codes + added decoded `*Label` columns |
| **Skewed Continuous Outliers** | 114 high-income records (`>$16,583.50`) & 104 long-tenure (`>18 yrs`) | **Retained** (valid senior/executive profiles); added banded columns |

---

## 2. Numerical vs. Categorical Column Classification (Guideline 3)
Properly distinguishing statistical types prevents invalid aggregations (e.g., averaging `JobSatisfaction` or `EmployeeNumber` blindly without context):

- **Identifier Column (1):** `EmployeeNumber` (unique ID `1–2068`; excluded from statistical modeling/means).
- **Constant / Zero-Variance Columns Dropped (3):** `EmployeeCount`, `Over18`, `StandardHours`.
- **Numerical Columns (14):**
  - *Continuous / Rate Metrics (3):* `MonthlyIncome` (`$1,009–$19,999`), `DailyRate` (`102–1,499`), `MonthlyRate` (`2,094–26,999`).
  - *Discrete Counts & Tenure/Age (11):* `Age` (`18–60`), `DistanceFromHome` (`1–29`), `HourlyRate` (`30–100`), `NumCompaniesWorked` (`0–9`), `PercentSalaryHike` (`11–25`), `TotalWorkingYears` (`0–40`), `TrainingTimesLastYear` (`0–6`), `YearsAtCompany` (`0–40`), `YearsInCurrentRole` (`0–18`), `YearsSinceLastPromotion` (`0–15`), `YearsWithCurrManager` (`0–17`).
- **Categorical Columns (17):**
  - *Nominal (7):* `Attrition` (Target: `No`/`Yes`), `Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus`, `OverTime` (`No`/`Yes`).
  - *Ordinal — String (1):* `BusinessTravel` (`Non-Travel` < `Travel_Rarely` < `Travel_Frequently`).
  - *Ordinal — Integer-Encoded (9):* `Education` (`1–5`), `EnvironmentSatisfaction` (`1–4`), `JobInvolvement` (`1–4`), `JobLevel` (`1–5`), `JobSatisfaction` (`1–4`), `PerformanceRating` (`3–4`), `RelationshipSatisfaction` (`1–4`), `StockOptionLevel` (`0–3`), `WorkLifeBalance` (`1–4`).

---

## 3. Logical Consistency & Outlier Analysis
### 3.1 Cross-Field Logical Consistency Checks
All 1,470 rows passed five domain-integrity rules with **0 errors**:
1. `YearsAtCompany <= TotalWorkingYears` → **0 violations**
2. `YearsInCurrentRole <= YearsAtCompany` → **0 violations**
3. `YearsWithCurrManager <= YearsAtCompany` → **0 violations**
4. `YearsSinceLastPromotion <= YearsAtCompany` → **0 violations**
5. `Age - TotalWorkingYears >= 14` (minimum plausible working age) → **0 violations**

### 3.2 IQR Outlier Assessment (`1.5 × IQR` Rule)
| Feature | Q1 | Q3 | IQR | Upper Bound | Outlier Count | Decision |
|---|---|---|---|---|---|---|
| `MonthlyIncome` | $2,911 | $8,380 | $5,469 | $16,583.50 | 114 | **Retain** — genuine Level 4–5 Managers/Directors |
| `TotalWorkingYears` | 6.0 | 15.0 | 9.0 | 28.5 yrs | 63 | **Retain** — valid senior career veterans |
| `YearsAtCompany` | 3.0 | 9.0 | 6.0 | 18.0 yrs | 104 | **Retain** — long-tenured employees |
| `YearsSinceLastPromotion` | 0.0 | 3.0 | 3.0 | 7.5 yrs | 107 | **Retain** — key retention signal for stagnation |
| `NumCompaniesWorked` | 1.0 | 4.0 | 3.0 | 8.5 | 52 | **Retain** — valid career-hopper history |
| `TrainingTimesLastYear` | 2.0 | 3.0 | 1.0 | [0.5, 4.5] | 238 | **Retain** — bounded discrete count (`0–6`) |

*Key Modeling Note:* Because `MonthlyIncome` is right-skewed (`Mean = $6,502.93` vs `Median = $4,930.00`), both **mean and median** are reported in EDA, and `IncomeBand` was engineered for robust segmentation.

---

## 4. Complete Data Dictionary (35 Raw + 16 Engineered/Decoded Columns)
*(Full CSV version available at `data/Data_Dictionary.csv`)*

| Column | Type | Classification | Range / Categories | Missing | Description & Action |
|---|---|---|---|---|---|
| `Age` | Int | Numerical (Discrete) | `18–60` (Mean `36.92`) | 0 | Employee age; binned into `AgeGroup` |
| `Attrition` | Str | Categorical (Target) | `No` (1,233), `Yes` (237) | 0 | Target variable; added `AttritionFlag` (0/1) |
| `BusinessTravel` | Str | Categorical (Ordinal) | `Non-Travel`, `Travel_Rarely`, `Travel_Frequently` | 0 | Business travel frequency |
| `DailyRate` | Int | Numerical | `102–1,499` | 0 | Daily pay rate metric |
| `Department` | Str | Categorical (Nominal) | `R&D`, `Sales`, `Human Resources` | 0 | Organizational unit |
| `DistanceFromHome` | Int | Numerical (Discrete) | `1–29` | 0 | Commute distance; binned into `DistanceBand` |
| `Education` | Int | Categorical (Ordinal) | `1` Below College – `5` Doctor | 0 | Education level; added `EducationLabel` |
| `EducationField` | Str | Categorical (Nominal) | `Life Sciences`, `Medical`, `Marketing`, `Tech Degree`, `HR`, `Other` | 0 | Academic specialization |
| `EmployeeCount` | Int | Constant | Always `1` | 0 | **DROPPED** (zero variance) |
| `EmployeeNumber` | Int | Identifier | `1–2,068` (1,470 unique) | 0 | Primary key ID |
| `EnvironmentSatisfaction` | Int | Categorical (Ordinal) | `1` Low – `4` Very High | 0 | Workplace environment rating + `*Label` |
| `Gender` | Str | Categorical (Nominal) | `Male` (882), `Female` (588) | 0 | Employee gender |
| `HourlyRate` | Int | Numerical (Discrete) | `30–100` | 0 | Hourly compensation rate |
| `JobInvolvement` | Int | Categorical (Ordinal) | `1` Low – `4` Very High | 0 | Job engagement score + `*Label` |
| `JobLevel` | Int | Categorical (Ordinal) | `1` Entry – `5` Executive | 0 | Organizational grade + `JobLevelLabel` |
| `JobRole` | Str | Categorical (Nominal) | 9 distinct roles | 0 | Specific role title |
| `JobSatisfaction` | Int | Categorical (Ordinal) | `1` Low – `4` Very High | 0 | Job satisfaction rating + `*Label` |
| `MaritalStatus` | Str | Categorical (Nominal) | `Married`, `Single`, `Divorced` | 0 | Marital status |
| `MonthlyIncome` | Int | Numerical (Continuous) | `$1,009–$19,999` | 0 | Monthly salary; binned into `IncomeBand` |
| `MonthlyRate` | Int | Numerical (Continuous) | `2,094–26,999` | 0 | Monthly internal billing rate |
| `NumCompaniesWorked` | Int | Numerical (Discrete) | `0–9` | 0 | Prior employers count |
| `Over18` | Str | Constant | Always `Y` | 0 | **DROPPED** (zero variance) |
| `OverTime` | Str | Categorical (Binary) | `No` (1,054), `Yes` (416) | 0 | Overtime status; added `OverTimeFlag` |
| `PercentSalaryHike` | Int | Numerical (Discrete) | `11–25%` | 0 | Last salary increment percentage |
| `PerformanceRating` | Int | Categorical (Ordinal) | `3` Excellent, `4` Outstanding | 0 | Annual appraisal score + `PerformanceLabel` |
| `RelationshipSatisfaction` | Int | Categorical (Ordinal) | `1` Low – `4` Very High | 0 | Interpersonal satisfaction + `*Label` |
| `StandardHours` | Int | Constant | Always `80` | 0 | **DROPPED** (zero variance) |
| `StockOptionLevel` | Int | Categorical (Ordinal) | `0` None – `3` High | 0 | Equity grant tier + `StockOptionLabel` |
| `TotalWorkingYears` | Int | Numerical (Discrete) | `0–40` | 0 | Total career experience |
| `TrainingTimesLastYear` | Int | Numerical (Discrete) | `0–6` | 0 | Training sessions attended |
| `WorkLifeBalance` | Int | Categorical (Ordinal) | `1` Bad, `2` Good, `3` Better, `4` Best | 0 | Work-life balance score + `*Label` |
| `YearsAtCompany` | Int | Numerical (Discrete) | `0–40` | 0 | Company tenure; binned into `TenureBand` |
| `YearsInCurrentRole` | Int | Numerical (Discrete) | `0–18` | 0 | Tenure in current role |
| `YearsSinceLastPromotion` | Int | Numerical (Discrete) | `0–15` | 0 | Promotion wait; binned into `PromotionWaitBand` |
| `YearsWithCurrManager` | Int | Numerical (Discrete) | `0–17` | 0 | Tenure under current manager |

