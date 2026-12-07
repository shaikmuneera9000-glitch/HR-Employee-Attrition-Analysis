import pandas as pd

print("Pandas is ready!")


import pandas as pd

print("Pandas is ready!")

data = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

print(data.head())

##
import pandas as pd

# Read the HR dataset
data = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

# Display first five rows
print("FIRST FIVE EMPLOYEES")
print(data.head())

# Find total rows and columns
print("\nDATASET SIZE")
print(data.shape)

# Display column names
print("\nCOLUMN NAMES")
print(data.columns)

# Display dataset information
print("\nDATASET INFORMATION")
print(data.info())

###
import pandas as pd

data = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

print("MISSING VALUES")
print(data.isnull().sum())

##
print("\nDUPLICATE RECORDS")
print(data.duplicated().sum())

###
import pandas as pd

# Read dataset
data = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

# Check missing values
print("MISSING VALUES")
print(data.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(data.duplicated().sum())

# Check dataset dimensions
print("\nDATASET SHAPE")
print(data.shape)

###
import pandas as pd

# Read the dataset
data = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

# Count employees who stayed and left
print("EMPLOYEE ATTRITION COUNT")
print(data["Attrition"].value_counts())

##
# Calculate total employees
total_employees = len(data)

# Calculate employees who left
employees_left = (data["Attrition"] == "Yes").sum()

# Calculate attrition rate
attrition_rate = (employees_left / total_employees) * 100

# Display results
print("\nATTRITION ANALYSIS")
print("Total Employees:", total_employees)
print("Employees Left:", employees_left)
print("Attrition Rate:", round(attrition_rate, 2), "%")

###
# Attrition by Department

print("\nATTRITION BY DEPARTMENT")

department_attrition = pd.crosstab(
    data["Department"],
    data["Attrition"]
)

print(department_attrition)

##
# Calculate department-wise attrition percentage

print("\nDEPARTMENT-WISE ATTRITION RATE")

department_rate = pd.crosstab(
    data["Department"],
    data["Attrition"],
    normalize="index"
) * 100

print(department_rate.round(2))

##
# Attrition by Gender

print("\nATTRITION BY GENDER")

gender_attrition = pd.crosstab(
    data["Gender"],
    data["Attrition"]
)

print(gender_attrition)

##
# Gender-wise attrition percentage

print("\nGENDER-WISE ATTRITION RATE")

gender_rate = pd.crosstab(
    data["Gender"],
    data["Attrition"],
    normalize="index"
) * 100

print(gender_rate.round(2))

##
# Create age groups

data["AgeGroup"] = pd.cut(
    data["Age"],
    bins=[17, 25, 35, 45, 55, 60],
    labels=["18-25", "26-35", "36-45", "46-55", "56-60"]
)

# Attrition by age group

print("\nATTRITION BY AGE GROUP")

age_attrition = pd.crosstab(
    data["AgeGroup"],
    data["Attrition"]
)

print(age_attrition)

##
# Age-wise attrition percentage

print("\nAGE-WISE ATTRITION RATE")

age_rate = pd.crosstab(
    data["AgeGroup"],
    data["Attrition"],
    normalize="index"
) * 100

print(age_rate.round(2))

##
# Attrition by Overtime

print("\nATTRITION BY OVERTIME")

overtime_attrition = pd.crosstab(
    data["OverTime"],
    data["Attrition"]
)

print(overtime_attrition)

##
# Overtime-wise attrition percentage

print("\nOVERTIME-WISE ATTRITION RATE")

overtime_rate = pd.crosstab(
    data["OverTime"],
    data["Attrition"],
    normalize="index"
) * 100

print(overtime_rate.round(2))

##
# Attrition by Job Satisfaction

print("\nATTRITION BY JOB SATISFACTION")

satisfaction_attrition = pd.crosstab(
    data["JobSatisfaction"],
    data["Attrition"]
)

print(satisfaction_attrition)

##
# Job satisfaction-wise attrition percentage

print("\nJOB SATISFACTION-WISE ATTRITION RATE")

satisfaction_rate = pd.crosstab(
    data["JobSatisfaction"],
    data["Attrition"],
    normalize="index"
) * 100

print(satisfaction_rate.round(2))

##
# Create Monthly Income Groups

data["IncomeGroup"] = pd.cut(
    data["MonthlyIncome"],
    bins=[0, 3000, 6000, 10000, 20000],
    labels=["0-3000", "3001-6000", "6001-10000", "10001-20000"]
)

# Attrition by Income Group

print("\nATTRITION BY MONTHLY INCOME")

income_attrition = pd.crosstab(
    data["IncomeGroup"],
    data["Attrition"]
)

print(income_attrition)

##
# Income-wise Attrition Rate

print("\nINCOME-WISE ATTRITION RATE")

income_rate = pd.crosstab(
    data["IncomeGroup"],
    data["Attrition"],
    normalize="index"
) * 100

print(income_rate.round(2))

##
# Attrition by Work-Life Balance

print("\nATTRITION BY WORK-LIFE BALANCE")

worklife_attrition = pd.crosstab(
    data["WorkLifeBalance"],
    data["Attrition"]
)

print(worklife_attrition)


# Work-Life Balance Attrition Rate

print("\nWORK-LIFE BALANCE-WISE ATTRITION RATE")

worklife_rate = pd.crosstab(
    data["WorkLifeBalance"],
    data["Attrition"],
    normalize="index"
) * 100

print(worklife_rate.round(2))

## # Attrition by Business Travel

print("\nATTRITION BY BUSINESS TRAVEL")

travel_attrition = pd.crosstab(
    data["BusinessTravel"],
    data["Attrition"]
)

print(travel_attrition)


# Business Travel Attrition Rate

print("\nBUSINESS TRAVEL-WISE ATTRITION RATE")

travel_rate = pd.crosstab(
    data["BusinessTravel"],
    data["Attrition"],
    normalize="index"
) * 100

print(travel_rate.round(2))

############
# =================================
# PART 1: EMPLOYEE BACKGROUND ANALYSIS
# =================================

# 1. Marital Status

print("\nATTRITION BY MARITAL STATUS")

print(pd.crosstab(data["MaritalStatus"], data["Attrition"]))

print("\nMARITAL STATUS ATTRITION RATE")

print((pd.crosstab(
    data["MaritalStatus"],
    data["Attrition"],
    normalize="index"
) * 100).round(2))


# 2. Job Role

print("\nATTRITION BY JOB ROLE")

print(pd.crosstab(data["JobRole"], data["Attrition"]))

print("\nJOB ROLE ATTRITION RATE")

print((pd.crosstab(
    data["JobRole"],
    data["Attrition"],
    normalize="index"
) * 100).round(2))


# 3. Environment Satisfaction

print("\nATTRITION BY ENVIRONMENT SATISFACTION")

print(pd.crosstab(data["EnvironmentSatisfaction"], data["Attrition"]))

print("\nENVIRONMENT SATISFACTION ATTRITION RATE")

print((pd.crosstab(
    data["EnvironmentSatisfaction"],
    data["Attrition"],
    normalize="index"
) * 100).round(2))

############
# =================================
# PART 2: EMPLOYEE EXPERIENCE ANALYSIS
# =================================

# 1. Years at Company

data["CompanyExperience"] = pd.cut(
    data["YearsAtCompany"],
    bins=[-1, 2, 5, 10, 20, 40],
    labels=["0-2", "3-5", "6-10", "11-20", "21-40"]
)

print("\nATTRITION BY YEARS AT COMPANY")

print(pd.crosstab(data["CompanyExperience"], data["Attrition"]))

print("\nYEARS AT COMPANY ATTRITION RATE")

print((pd.crosstab(
    data["CompanyExperience"],
    data["Attrition"],
    normalize="index"
) * 100).round(2))


# 2. Total Working Years

data["TotalExperience"] = pd.cut(
    data["TotalWorkingYears"],
    bins=[-1, 2, 5, 10, 20, 50],
    labels=["0-2", "3-5", "6-10", "11-20", "21+"]
)

print("\nATTRITION BY TOTAL WORKING YEARS")

print(pd.crosstab(data["TotalExperience"], data["Attrition"]))

print("\nTOTAL WORKING YEARS ATTRITION RATE")

print((pd.crosstab(
    data["TotalExperience"],
    data["Attrition"],
    normalize="index"
) * 100).round(2))


# 3. Years in Current Role

print("\nATTRITION BY YEARS IN CURRENT ROLE")

print(pd.crosstab(data["YearsInCurrentRole"], data["Attrition"]))

# 4. Years with Current Manager

print("\nATTRITION BY YEARS WITH CURRENT MANAGER")

print(pd.crosstab(data["YearsWithCurrManager"], data["Attrition"]))

##########
# =================================
# PART 3: ADDITIONAL FACTOR ANALYSIS
# =================================

# 1. Job Involvement

print("\nATTRITION BY JOB INVOLVEMENT")

print(pd.crosstab(data["JobInvolvement"], data["Attrition"]))

print("\nJOB INVOLVEMENT ATTRITION RATE")

print((pd.crosstab(
    data["JobInvolvement"],
    data["Attrition"],
    normalize="index"
) * 100).round(2))


# 2. Relationship Satisfaction

print("\nATTRITION BY RELATIONSHIP SATISFACTION")

print(pd.crosstab(data["RelationshipSatisfaction"], data["Attrition"]))

print("\nRELATIONSHIP SATISFACTION ATTRITION RATE")

print((pd.crosstab(
    data["RelationshipSatisfaction"],
    data["Attrition"],
    normalize="index"
) * 100).round(2))


# 3. Distance from Home

data["DistanceGroup"] = pd.cut(
    data["DistanceFromHome"],
    bins=[0, 5, 10, 15, 30],
    labels=["0-5", "6-10", "11-15", "16-30"]
)

print("\nATTRITION BY DISTANCE FROM HOME")

print(pd.crosstab(data["DistanceGroup"], data["Attrition"]))

print("\nDISTANCE-WISE ATTRITION RATE")

print((pd.crosstab(
    data["DistanceGroup"],
    data["Attrition"],
    normalize="index"
) * 100).round(2))


# 4. Number of Previous Companies

print("\nATTRITION BY NUMBER OF PREVIOUS COMPANIES")

print(pd.crosstab(data["NumCompaniesWorked"], data["Attrition"]))

print("\nPREVIOUS COMPANIES ATTRITION RATE")

print((pd.crosstab(
    data["NumCompaniesWorked"],
    data["Attrition"],
    normalize="index"
) * 100).round(2))


# =================================
# PART 4: VISUALIZATION
# =================================

############Graph
import matplotlib.pyplot as plt
import seaborn as sns

# Overall Employee Attrition Graph

plt.figure(figsize=(6, 4))

sns.countplot(data=data, x="Attrition")

plt.title("Overall Employee Attrition")
plt.xlabel("Employee Attrition")
plt.ylabel("Number of Employees")

plt.show()

##### graph2
# 1. Attrition by Department
plt.figure(figsize=(7, 5))
sns.countplot(data=data, x="Department", hue="Attrition")
plt.title("Employee Attrition by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.show()


# 2. Attrition by Gender
plt.figure(figsize=(6, 4))
sns.countplot(data=data, x="Gender", hue="Attrition")
plt.title("Employee Attrition by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.show()


# 3. Attrition by Age Group
plt.figure(figsize=(8, 5))
sns.countplot(data=data, x="AgeGroup", hue="Attrition")
plt.title("Employee Attrition by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.show()


# 4. Attrition by Overtime
plt.figure(figsize=(6, 4))
sns.countplot(data=data, x="OverTime", hue="Attrition")
plt.title("Employee Attrition by Overtime")
plt.xlabel("Overtime")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.show()


# 5. Attrition by Job Satisfaction
plt.figure(figsize=(7, 5))
sns.countplot(data=data, x="JobSatisfaction", hue="Attrition")
plt.title("Employee Attrition by Job Satisfaction")
plt.xlabel("Job Satisfaction Level")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.show()


# 5. Attrition by Job Satisfaction
plt.figure(figsize=(7, 5))
sns.countplot(data=data, x="JobSatisfaction", hue="Attrition")
plt.title("Employee Attrition by Job Satisfaction")
plt.xlabel("Job Satisfaction Level")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.show()

############graph3
# ==========================================
# PART 3: ADDITIONAL ATTRITION VISUALIZATIONS
# ==========================================

import os

# Create a folder to save all graphs
os.makedirs("charts", exist_ok=True)

# List of graphs to generate
chart_details = [
    ("IncomeGroup", "Attrition by Monthly Income", "Monthly Income", "monthly_income.png"),
    ("WorkLifeBalance", "Attrition by Work-Life Balance", "Work-Life Balance", "work_life_balance.png"),
    ("BusinessTravel", "Attrition by Business Travel", "Business Travel", "business_travel.png"),
    ("MaritalStatus", "Attrition by Marital Status", "Marital Status", "marital_status.png"),
    ("JobRole", "Attrition by Job Role", "Job Role", "job_role.png"),
    ("EnvironmentSatisfaction", "Attrition by Environment Satisfaction", "Environment Satisfaction", "environment_satisfaction.png")
]

# Generate all six graphs
for column, title, xlabel, filename in chart_details:

    plt.figure(figsize=(9, 5))

    sns.countplot(
        data=data,
        x=column,
        hue="Attrition",
        order=data[column].value_counts().index,
        hue_order=["No", "Yes"]
    )

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Number of Employees")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()

    # Save graph
    plt.savefig("charts/" + filename, dpi=300)

    plt.show()
    plt.close()

print("All six additional graphs created and saved successfully!")

###########
# ==========================================
# HR EMPLOYEE ATTRITION ANALYSIS
# KEY FINDINGS AND RECOMMENDATIONS
# ==========================================

print("\n========== KEY FINDINGS ==========\n")

print("1. Overall Attrition:")
print("   237 out of 1470 employees left the company.")
print("   Overall attrition rate is 16.12%.")

print("\n2. Department:")
print("   Sales has the highest attrition rate (20.63%).")

print("\n3. Age:")
print("   Employees aged 18-25 have the highest attrition rate (35.77%).")

print("\n4. Overtime:")
print("   Employees working overtime have a 30.53% attrition rate.")

print("\n5. Monthly Income:")
print("   Employees earning 0-3000 have the highest attrition rate (28.61%).")

print("\n6. Work-Life Balance:")
print("   Employees with a score of 1 have the highest attrition rate (31.25%).")

print("\n7. Business Travel:")
print("   Frequent travelers have the highest attrition rate (24.91%).")

print("\n8. Marital Status:")
print("   Single employees have the highest attrition rate (25.53%).")

print("\n9. Job Role:")
print("   Sales Representatives have the highest attrition rate (39.76%).")

print("\n10. Company Experience:")
print("    Employees with 0-2 years at the company have the highest attrition rate (29.82%).")

print("\n11. Total Work Experience:")
print("    Employees with 0-2 years of total experience have the highest attrition rate (43.90%).")

print("\n12. Job Involvement:")
print("    Employees with the lowest involvement score have the highest attrition rate (33.73%).")


print("\n========== BUSINESS RECOMMENDATIONS ==========\n")

print("1. Improve employee retention in the Sales department.")
print("2. Provide additional support and mentoring to younger employees.")
print("3. Monitor overtime and encourage a healthy work-life balance.")
print("4. Review salary satisfaction among lower-income employees.")
print("5. Improve the onboarding experience for new employees.")
print("6. Understand the challenges faced by Sales Representatives.")
print("7. Conduct regular employee satisfaction surveys.")

print("\n========== PROJECT SUMMARY ==========")
print("HR Employee Attrition Analysis completed successfully.")