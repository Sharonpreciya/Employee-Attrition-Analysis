# Exploratory Data Analysis (EDA) Report
**Project:** Employee Attrition Analysis Project (Aenexz Internship Mini Project)  
**Dataset:** `Cleaned_HR_Employee_Attrition.csv` (`N = 1,470` employees)

---

## 1. Key HR Metrics (KPIs)
| KPI Metric | Overall (`N = 1,470`) | Attrition = Yes (`n = 237`) | Attrition = No (`n = 1,233`) | Delta / Observation |
|---|---|---|---|---|
| **Headcount & Share** | 1,470 (100.00%) | **237 (16.12%)** | **1,233 (83.88%)** | Baseline attrition rate: **16.12%** |
| **Average Age** | 36.92 yrs | **33.61 yrs** | 37.56 yrs | Departed staff are **3.95 yrs younger** |
| **Average Monthly Income** | $6,502.93 | **$4,787.09** | $6,832.74 | Departed earn **29.94% less** on average |
| **Median Monthly Income** | $4,930.00 | **$3,202.00** | $5,204.00 | Median income gap is **$2,002/month** |
| **Average Company Tenure** | 7.01 yrs | **5.13 yrs** | 7.37 yrs | Departed have **2.24 yrs shorter tenure** |
| **Avg Distance From Home** | 9.19 km | **10.63 km** | 8.92 km | Longer commutes increase turnover risk |
| **Avg Job Satisfaction (1–4)** | 2.73 | **2.47** | 2.78 | Lower satisfaction among departed staff |
| **Avg Work-Life Balance (1–4)** | 2.76 | **2.66** | 2.78 | Bad balance (rating 1) spikes attrition |
| **Overtime Workforce** | 416 (28.30%) | **127 (53.59% of exits)** | 289 (23.44% of active) | Over half of all exits worked overtime |
| **Monthly Base Payroll** | $9,559,309 | **$1,134,541 / mo** | $8,424,768 / mo | **$13.61M annualized** base payroll turned over |

---

## 2. Segment-Wise Attrition Analysis (Guideline 6)

### 2.1 Department & Job Role Breakdown
- **By Department:**
  - **Sales:** **20.63%** attrition (92 / 446; 38.82% of all exits) — highest attrition rate.
  - **Human Resources:** **19.05%** attrition (12 / 63; 5.06% of all exits).
  - **Research & Development:** **13.84%** attrition (133 / 961; 56.12% of all exits) — lowest rate, largest absolute headcount loss.

- **By Job Role:**
| Job Role | Total | Left | Attrition Rate | Share of All Exits | Avg Monthly Income |
|---|---|---|---|---|---|
| **Sales Representative** | 83 | 33 | **39.76%** | 13.92% | $2,626.00 |
| **Laboratory Technician** | 259 | 62 | **23.94%** | 26.16% | $3,237.17 |
| **Human Resources** | 52 | 12 | **23.08%** | 5.06% | $4,235.75 |
| **Sales Executive** | 326 | 57 | **17.48%** | 24.05% | $6,924.28 |
| **Research Scientist** | 292 | 47 | **16.10%** | 19.83% | $3,239.97 |
| **Manufacturing Director** | 145 | 10 | **6.90%** | 4.22% | $7,295.14 |
| **Healthcare Representative** | 131 | 9 | **6.87%** | 3.80% | $7,528.76 |
| **Manager** | 102 | 5 | **4.90%** | 2.11% | $17,181.68 |
| **Research Director** | 80 | 2 | **2.50%** | 0.84% | $16,033.55 |

### 2.2 Demographics, Travel & Tenure Segments
- **Age Group:** **18–25** exhibits **35.77%** attrition (44/123), **26–35** has **19.14%** (116/606 — nearly half of all exits at **48.95%**), while **36–45** drops sharply to **9.19%** (43/468).
- **Marital Status:** **Single** employees leave at **25.53%** (120/470 — **50.63%** of all exits), more than **2x** the rate of **Married** (**12.48%**) and **Divorced** (**10.09%**) peers.
- **Gender:** **Male** **17.01%** (150/882) vs **Female** **14.80%** (87/588) — modest 2.21 pp gap.
- **Business Travel:** `Travel_Frequently` suffers **24.91%** attrition (69/277) vs `Travel_Rarely` (**14.96%**) and `Non-Travel` (**8.00%** — **3.1x** difference).
- **Company Tenure:** First-year hires (**0–1 yrs**) experience **34.88%** attrition (75/215 — **31.65%** of total turnover), declining steadily to **18.43%** (2–3 yrs), **13.07%** (4–5 yrs), **12.28%** (6–10 yrs), and **8.13%** (11+ yrs).
- **Commute Distance:** Employees living **21+ km** away leave at **22.06%** vs **13.77%** for **1–5 km** commuters.

---

## 3. Core Drivers: Salary, Overtime, Satisfaction & Work-Life Balance (Guideline 7)

### 3.1 Overtime — The Single Strongest Risk Multiplier (`r = +0.2461`)
- **OverTime = Yes:** **30.53%** attrition (127 / 416) — **53.59%** of all company exits come from the 28.3% of staff working overtime.
- **OverTime = No:** **10.44%** attrition (110 / 1,054).

### 3.2 Compensation, Job Level & Equity
- **Income Band:** Staff earning **< $3,000/month** leave at **28.61%** (113/395 — **47.68%** of all exits), compared to **12.72%** (`$3k–$6k`), **12.00%** (`$6k–$10k`), and **3.76%** (`$15k+`).
- **Job Level:** Entry-level (**Level 1**) has **26.34%** attrition (143/543 — **60.34%** of all departures), vs **9.74%** (Level 2) and **4.72%** (Level 4).
- **Percent Salary Hike & Performance Rating:** Virtually **zero correlation** with attrition (`r = -0.0135` and `r = +0.0029`), proving that marginal annual % hikes do not offset low base pay or overtime burnout.
- **Stock Option Level:** Employees with **0 stock options** leave at **24.41%** (154/631 — **64.98%** of all exits) vs **9.40%** (Level 1) and **7.59%** (Level 2).

### 3.3 Job Satisfaction, Environment Satisfaction & Work-Life Balance
- **Job Satisfaction:** Rating `1 (Low)` has **22.84%** attrition (66/289) vs `4 (Very High)` at **11.33%** (52/459) — a **2.0x** spread.
- **Environment Satisfaction:** Rating `1 (Low)` has **25.35%** attrition (72/284) vs `4 (Very High)` at **13.45%** (60/446).
- **Work-Life Balance:** Rating `1 (Bad)` spikes to **31.25%** attrition (25/80) vs `3 (Better)` at **14.22%** (127/893).
- **Job Involvement:** Rating `1 (Low)` spikes to **33.73%** attrition (28/83) vs `4 (Very High)` at **9.03%** (13/144).

### 3.4 Two-Way Interaction Hotspots (Compounding Risk)
| Compound Risk Segment | Headcount | Left | Attrition Rate | Multiplier vs Baseline (16.12%) |
|---|---|---|---|---|
| **Income `< $3k` + OverTime = Yes** | 114 | 64 | **56.14%** | **3.48x** |
| **Job Level 1 + OverTime = Yes** | 156 | 82 | **52.56%** | **3.26x** |
| **Single + OverTime = Yes** | 131 | 65 | **49.62%** | **3.08x** |
| **WorkLifeBalance 1 (Bad) + OverTime = Yes** | 22 | 10 | **45.45%** | **2.82x** |
| **Sales Dept + OverTime = Yes** | 128 | 48 | **37.50%** | **2.33x** |

---

## 4. Correlation Analysis (Pearson `r` with Attrition `Yes=1`)
| Rank | Feature | Correlation (`r`) | Direction & Interpretation |
|---|---|---|---|
| 1 | `OverTime (Yes=1)` | **+0.2461** | Strongest positive driver of attrition |
| 2 | `MaritalStatus (Single=1)` | **+0.1754** | Higher mobility & lower switching cost |
| 3 | `TotalWorkingYears` | **-0.1711** | More experienced staff are significantly more stable |
| 4 | `JobLevel` | **-0.1691** | Seniority strongly reduces attrition |
| 5 | `YearsInCurrentRole` | **-0.1605** | Role stability lowers exit propensity |
| 6 | `MonthlyIncome` | **-0.1598** | Higher base compensation reduces exits |
| 7 | `Age` | **-0.1592** | Older employees exhibit much lower turnover |
| 8 | `JobRole (Sales Rep=1)` | **+0.1572** | Highest-risk specific role |
| 9 | `YearsWithCurrManager` | **-0.1562** | Stable manager relationships improve retention |
| 10 | `StockOptionLevel` | **-0.1371** | Equity grants create strong retention lock-in |
| 11 | `YearsAtCompany` | **-0.1344** | Longer tenure correlates with loyalty |
| 12 | `JobInvolvement` | **-0.1300** | Higher engagement lowers turnover |
| 13 | `BusinessTravel (Frequent=1)` | **+0.1151** | Frequent travel strains work-life balance |
| 14 | `JobSatisfaction` | **-0.1035** | Higher satisfaction halves attrition |
| 15 | `EnvironmentSatisfaction` | **-0.1034** | Healthy workplace environment reduces exits |

