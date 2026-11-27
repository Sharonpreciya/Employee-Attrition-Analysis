# Employee Attrition Analysis Project — Aenexz Internship Mini Project

## Project Overview
This project analyzes employee attrition data (`N = 1,470` employees, `35` raw attributes) to uncover the root causes of employee turnover, quantify key HR KPIs, build an interactive BI dashboard, and deliver data-backed retention recommendations for leadership.

## Deliverables Included (LMS Ready)
| Deliverable | File(s) | Purpose |
|---|---|---|
| **Master LMS Report (All-in-One)** | `deliverables/00_Complete_Project_Report_LMS.pdf` | Single combined PDF (Cover + Data Cleaning + Data Dictionary + EDA + Visuals + Insights & Recommendations) |
| **1. Data Cleaning Report** | `deliverables/01_Data_Cleaning_Report.pdf` (& `.md`) | Quality audit, zero-variance column removal, logical checks, outlier analysis, Data Dictionary |
| **2. EDA Report** | `deliverables/02_EDA_Report.pdf` (& `.md`) | HR KPIs, univariate/bivariate analysis, segment & interaction breakdowns, correlation matrix, charts |
| **3. Interactive Dashboard** | `deliverables/03_Interactive_Dashboard.html` (+ `03_Dashboard_Preview.pdf`) | 100% offline-ready interactive BI dashboard with live slicers & dynamic KPIs |
| **Power BI / Tableau Guide** | `deliverables/03_PowerBI_Tableau_Build_Guide.md` | Exact DAX measures & 4-quadrant layout to load `Cleaned_HR_Employee_Attrition.csv` into Power BI Desktop / Tableau |
| **4. Business Insights & Recommendations** | `deliverables/04_Business_Insights_and_Recommendations.pdf` (& `.md`) | Executive findings, attrition risk personas, prioritized 0–12 month retention roadmap |
| **Data & Code** | `data/cleaned/Cleaned_HR_Employee_Attrition.csv`, `data/Data_Dictionary.csv`, `scripts/` | Cleaned 48-column BI-ready dataset & reproducible Python/PowerShell scripts |

## Key Headline Findings (Verified on `N = 1,470`)
- **Overall Attrition Rate**: **16.12%** (237 departed vs. 1,233 active; 83.88% retention rate).
- **#1 Driver — Overtime Burnout (`r = +0.2461`)**: Overtime workers leave at **30.53%** (127/416) vs. **10.44%** (110/1,054) for non-overtime staff — nearly **3x higher**.
- **Critical Hotspot (`< $3k Income + OverTime`)**: **56.14% attrition** (64 of 114 left). Entry-level (`JobLevel 1`) + OverTime is **52.56%** (82 of 156 left).
- **Highest-Risk Roles**: Sales Representatives (**39.76%**), Laboratory Technicians (**23.94%**), and Human Resources (**23.08%**).
- **Compensation & Equity Gap**: Departed employees earned **29.9% less** on average (**$4,787/mo** vs. **$6,833/mo**). Employees with zero stock options (`StockOptionLevel = 0`) account for **64.98%** of all departures (**24.41%** attrition vs. **7.59%–9.40%** for levels 1–2).
- **Early-Tenure & Young Talent**: Employees aged **18–25** leave at **35.77%**, and employees in their **first 0–1 year** leave at **34.88%** (accounting for **31.65%** of all attrition).

## How to Use
1. **View the Interactive Dashboard**: Double-click `deliverables/03_Interactive_Dashboard.html` in any browser (works completely offline) and use the top slicers to filter by Department, OverTime, Gender, Job Level, Marital Status, or Business Travel.
2. **Upload to LMS Portal**:
   - If LMS accepts a **single PDF**: Upload `deliverables/00_Complete_Project_Report_LMS.pdf`.
   - If LMS accepts **multiple files**: Upload the 4 PDFs in `deliverables/` plus `03_Interactive_Dashboard.html`.
   - If LMS accepts a **ZIP folder**: Upload `Employee_Attrition_Analysis_LMS_Submission.zip`.

