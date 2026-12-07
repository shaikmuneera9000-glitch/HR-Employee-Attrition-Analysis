# HR Employee Attrition Analysis

## 1. Project Overview

Employee attrition refers to employees leaving an organization. High employee attrition can affect productivity, recruitment costs, and organizational performance.

This project analyzes employee data to identify patterns and factors associated with employee attrition. The goal is to help organizations understand employee turnover and develop better employee retention strategies.

## 2. Problem Statement

Organizations often face challenges in retaining employees. This project explores employee information to identify groups with higher attrition rates and understand how factors such as age, income, job satisfaction, overtime, and work-life balance are associated with employees leaving the organization.

## 3. Project Objectives

- Analyze employee attrition patterns.
- Calculate the overall attrition rate.
- Identify departments and job roles with higher attrition.
- Study the relationship between employee satisfaction and attrition.
- Analyze the impact of experience, income, and overtime.
- Create visualizations to communicate findings.
- Suggest recommendations to improve employee retention.

## 4. Tools and Technologies

- Python
- Pandas
- Matplotlib
- Seaborn
- Visual Studio Code
- CSV Dataset

## 5. Dataset Description

The project uses the IBM HR Employee Attrition dataset.

- Total employee records: 1,470
- Total columns: 35
- Numerical columns: 26
- Categorical columns: 9

The dataset contains information about employee age, department, job role, monthly income, job satisfaction, work-life balance, overtime, experience, and attrition status.

## 6. Data Cleaning and Preparation

The following data preparation steps were performed:

- Loaded the CSV dataset using Pandas.
- Examined the first five employee records.
- Checked dataset dimensions and column names.
- Checked data types and dataset information.
- Identified missing values.
- Checked duplicate records.
- Created groups for age, income, company experience, total experience, and distance from home.

Results:
- Missing values: 0
- Duplicate records: 0
- Dataset size: 1,470 rows and 35 columns.

## 7. Exploratory Data Analysis

The following areas were analyzed:

1. Overall employee attrition.
2. Department-wise attrition.
3. Gender-wise attrition.
4. Age-group attrition.
5. Overtime and attrition.
6. Job satisfaction.
7. Monthly income.
8. Work-life balance.
9. Business travel.
10. Marital status.
11. Job role.
12. Environment satisfaction.
13. Years at company.
14. Total working experience.
15. Years in current role.
16. Years with current manager.
17. Job involvement.
18. Relationship satisfaction.
19. Distance from home.
20. Number of previous companies.

## 8. Key Findings

### Overall Attrition

- Total employees: 1,470
- Employees who left: 237
- Employees who stayed: 1,233
- Overall attrition rate: 16.12%

### Department

The Sales department has the highest attrition rate at 20.63%.

### Age

Employees aged 18–25 have the highest attrition rate at 35.77%.

### Overtime

Employees working overtime have an attrition rate of 30.53%, compared with 10.44% among employees not working overtime.

### Monthly Income

Employees earning between 0 and 3,000 have the highest attrition rate at 28.61%.

### Work-Life Balance

Employees with a work-life balance score of 1 have the highest attrition rate at 31.25%.

### Business Travel

Employees who travel frequently have an attrition rate of 24.91%.

### Marital Status

Single employees have the highest attrition rate at 25.53%.

### Job Role

Sales Representatives have the highest attrition rate at 39.76%.

### Company Experience

Employees with 0–2 years at the company have an attrition rate of 29.82%.

### Total Working Experience

Employees with 0–2 years of total work experience have the highest attrition rate at 43.90%.

### Job Involvement

Employees with the lowest job involvement score have an attrition rate of 33.73%.

## 9. Business Recommendations

Based on the analysis, the following recommendations are suggested:

1. Improve employee retention strategies in the Sales department.
2. Provide mentoring and career development opportunities for younger employees.
3. Monitor overtime and encourage a healthy work-life balance.
4. Review compensation and employee satisfaction among lower-income groups.
5. Improve onboarding and support for newly recruited employees.
6. Understand the challenges faced by Sales Representatives.
7. Conduct regular employee satisfaction surveys.
8. Develop career growth opportunities to improve employee engagement.

## 10. Conclusion

This project analyzed 1,470 employee records to understand employee attrition patterns.

The analysis identified higher attrition rates among employees with less work experience, Sales Representatives, younger employees, and employees working overtime.

The findings can help HR teams identify employee groups that may need additional support and develop better employee retention strategies.

This project provided practical experience in Python, Pandas, data cleaning, exploratory data analysis, and data visualization.

## 11. Project Limitations

- The analysis is based on the available dataset.
- The results show associations and do not prove that a particular factor causes attrition.
- Further statistical analysis and predictive modeling could provide additional insights.