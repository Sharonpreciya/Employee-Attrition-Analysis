$ErrorActionPreference = "Stop"

$projectRoot = "c:\Users\sharo\.antigravity-ide\Employee_Attrition_Analysis_Project"
$rawDir = Join-Path $projectRoot "data\raw"
$cleanDir = Join-Path $projectRoot "data\cleaned"
$scriptsDir = Join-Path $projectRoot "scripts"
$delivDir = Join-Path $projectRoot "deliverables"
$scratchDir = "C:\Users\sharo\.gemini\antigravity\brain\9330d986-b838-48c0-be81-a18d82f2e9a7\scratch"

New-Item -ItemType Directory -Force -Path $rawDir, $cleanDir, $scriptsDir, $delivDir | Out-Null

$sourceCsv = Join-Path $scratchDir "project_data\WA_Fn-UseC_-HR-Employee-Attrition.csv"
$rawCsv = Join-Path $rawDir "WA_Fn-UseC_-HR-Employee-Attrition.csv"
Copy-Item -Path $sourceCsv -Destination $rawCsv -Force

$data = Import-Csv $rawCsv

$eduMap = @{"1"="Below College";"2"="College";"3"="Bachelor";"4"="Master";"5"="Doctor"}
$satMap = @{"1"="Low";"2"="Medium";"3"="High";"4"="Very High"}
$wlbMap = @{"1"="Bad";"2"="Good";"3"="Better";"4"="Best"}
$perfMap = @{"1"="Low";"2"="Good";"3"="Excellent";"4"="Outstanding"}
$stockMap = @{"0"="None";"1"="Low";"2"="Medium";"3"="High"}
$jobLvlMap = @{"1"="Entry Level";"2"="Junior/Mid";"3"="Senior";"4"="Manager/Lead";"5"="Executive"}

$cleanedRows = New-Object System.Collections.Generic.List[object]

foreach ($r in $data) {
    $age = [int]$r.Age
    $ageBand = if ($age -le 25) { "18-25" } elseif ($age -le 35) { "26-35" } elseif ($age -le 45) { "36-45" } elseif ($age -le 55) { "46-55" } else { "56+" }
    
    $inc = [int]$r.MonthlyIncome
    $incBand = if ($inc -lt 3000) { '< $3k' } elseif ($inc -lt 6000) { '$3k-$6k' } elseif ($inc -lt 10000) { '$6k-$10k' } elseif ($inc -lt 15000) { '$10k-$15k' } else { '$15k+' }
    
    $ten = [int]$r.YearsAtCompany
    $tenBand = if ($ten -le 1) { "0-1 yrs" } elseif ($ten -le 3) { "2-3 yrs" } elseif ($ten -le 5) { "4-5 yrs" } elseif ($ten -le 10) { "6-10 yrs" } else { "11+ yrs" }
    
    $dist = [int]$r.DistanceFromHome
    $distBand = if ($dist -le 5) { "1-5 km" } elseif ($dist -le 10) { "6-10 km" } elseif ($dist -le 20) { "11-20 km" } else { "21+ km" }

    $promo = [int]$r.YearsSinceLastPromotion
    $promoBand = if ($promo -eq 0) { "0 yrs" } elseif ($promo -le 2) { "1-2 yrs" } elseif ($promo -le 5) { "3-5 yrs" } else { "6+ yrs" }

    $attFlag = if ($r.Attrition -eq "Yes") { 1 } else { 0 }
    $otFlag = if ($r.OverTime -eq "Yes") { 1 } else { 0 }

    # Drop zero-variance columns: EmployeeCount, Over18, StandardHours
    $obj = [ordered]@{
        EmployeeNumber = [int]$r.EmployeeNumber
        Attrition = $r.Attrition
        AttritionFlag = $attFlag
        Age = $age
        AgeGroup = $ageBand
        Gender = $r.Gender
        MaritalStatus = $r.MaritalStatus
        Department = $r.Department
        JobRole = $r.JobRole
        JobLevel = [int]$r.JobLevel
        JobLevelLabel = $jobLvlMap[$r.JobLevel]
        BusinessTravel = $r.BusinessTravel
        DistanceFromHome = $dist
        DistanceBand = $distBand
        Education = [int]$r.Education
        EducationLabel = $eduMap[$r.Education]
        EducationField = $r.EducationField
        DailyRate = [int]$r.DailyRate
        HourlyRate = [int]$r.HourlyRate
        MonthlyIncome = $inc
        IncomeBand = $incBand
        MonthlyRate = [int]$r.MonthlyRate
        PercentSalaryHike = [int]$r.PercentSalaryHike
        StockOptionLevel = [int]$r.StockOptionLevel
        StockOptionLabel = $stockMap[$r.StockOptionLevel]
        OverTime = $r.OverTime
        OverTimeFlag = $otFlag
        PerformanceRating = [int]$r.PerformanceRating
        PerformanceLabel = $perfMap[$r.PerformanceRating]
        EnvironmentSatisfaction = [int]$r.EnvironmentSatisfaction
        EnvironmentSatisfactionLabel = $satMap[$r.EnvironmentSatisfaction]
        JobInvolvement = [int]$r.JobInvolvement
        JobInvolvementLabel = $satMap[$r.JobInvolvement]
        JobSatisfaction = [int]$r.JobSatisfaction
        JobSatisfactionLabel = $satMap[$r.JobSatisfaction]
        RelationshipSatisfaction = [int]$r.RelationshipSatisfaction
        RelationshipSatisfactionLabel = $satMap[$r.RelationshipSatisfaction]
        WorkLifeBalance = [int]$r.WorkLifeBalance
        WorkLifeBalanceLabel = $wlbMap[$r.WorkLifeBalance]
        NumCompaniesWorked = [int]$r.NumCompaniesWorked
        TotalWorkingYears = [int]$r.TotalWorkingYears
        TrainingTimesLastYear = [int]$r.TrainingTimesLastYear
        YearsAtCompany = $ten
        TenureBand = $tenBand
        YearsInCurrentRole = [int]$r.YearsInCurrentRole
        YearsSinceLastPromotion = $promo
        PromotionWaitBand = $promoBand
        YearsWithCurrManager = [int]$r.YearsWithCurrManager
    }
    $cleanedRows.Add([PSCustomObject]$obj)
}

$cleanedCsv = Join-Path $cleanDir "Cleaned_HR_Employee_Attrition.csv"
$cleanedRows | Export-Csv -Path $cleanedCsv -NoTypeInformation -Encoding UTF8

# Export compact JSON for the interactive HTML dashboard (short keys to keep file light and super fast)
$compact = $cleanedRows | ForEach-Object {
    @{
        id = $_.EmployeeNumber
        a  = $_.AttritionFlag
        ag = $_.Age
        ab = $_.AgeGroup
        g  = $_.Gender
        ms = $_.MaritalStatus
        dp = $_.Department
        jr = $_.JobRole
        jl = $_.JobLevel
        bt = $_.BusinessTravel
        df = $_.DistanceFromHome
        db = $_.DistanceBand
        ed = $_.EducationLabel
        ef = $_.EducationField
        mi = $_.MonthlyIncome
        ib = $_.IncomeBand
        sh = $_.PercentSalaryHike
        so = $_.StockOptionLevel
        ot = $_.OverTime
        pr = $_.PerformanceRating
        es = $_.EnvironmentSatisfaction
        ji = $_.JobInvolvement
        js = $_.JobSatisfaction
        rs = $_.RelationshipSatisfaction
        wb = $_.WorkLifeBalance
        tw = $_.TotalWorkingYears
        yc = $_.YearsAtCompany
        tb = $_.TenureBand
        yr = $_.YearsInCurrentRole
        yp = $_.YearsSinceLastPromotion
        ym = $_.YearsWithCurrManager
    }
}
$compactJson = $compact | ConvertTo-Json -Compress
$jsonPath = Join-Path $scratchDir "dashboard_data.json"
[System.IO.File]::WriteAllText($jsonPath, $compactJson, [System.Text.Encoding]::UTF8)

Write-Output "Cleaned CSV rows: $($cleanedRows.Count), cols: $(($cleanedRows[0].PSObject.Properties | Measure-Object).Count)"
Write-Output "Saved cleaned CSV to: $cleanedCsv"
Write-Output "Saved compact JSON ($($compactJson.Length) chars) to: $jsonPath"
