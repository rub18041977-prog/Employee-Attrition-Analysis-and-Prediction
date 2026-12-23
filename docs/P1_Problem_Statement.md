# P1: Problem Statement, Objectives, and Business Questions

**Project:** Employee Attrition Analysis and Prediction

---

## 1. Problem Statement

Employee attrition raises a company's recruitment and training costs, disrupts team productivity, and causes loss of experienced staff. Many organizations notice that employees are leaving only after the resignation has happened, and they do not know which factors (such as salary, overtime, job satisfaction, or years since last promotion) drive the decision. This project analyzes employee data to identify the key drivers of attrition and to build a model that predicts which employees are at high risk of leaving, so that HR can act before they resign.

---

## 2. Measurable Objectives

1. **Profile attrition:** Calculate the overall attrition rate and break it down by at least 5 dimensions (department, job role, age group, gender, and overtime status) to find the highest-risk segments.
2. **Identify drivers:** Use statistical tests (chi-square or t-test) and correlation analysis to rank the top 5 factors most strongly associated with attrition.
3. **Predict attrition:** Build and compare at least 3 classification models (Logistic Regression, Random Forest, and Decision Tree or XGBoost) and aim for a recall of at least 70% on the attrition class, with ROC-AUC reported for each.
4. **Communicate findings:** Create a dashboard or report with at least 5 visualizations and 3 data-backed retention recommendations for HR.

---

## 3. Business Questions

1. What is the overall attrition rate, and which departments, job roles, and age groups have the highest rates?
2. Does compensation (monthly income, salary hike, stock options) differ significantly between employees who leave and those who stay?
3. How do work conditions (overtime, work-life balance, distance from home, business travel) affect the likelihood of leaving?
4. Is attrition linked to career growth factors such as years since last promotion, years at the company, training frequency, and job satisfaction?
5. Which employees are currently at highest risk of leaving, and what actions can HR take to retain them?

---

## 4. Important Notes

| Consideration | Guideline |
| :--- | :--- |
| **Planned Dataset** | IBM HR Analytics Employee Attrition & Performance from Kaggle |
| **Class Imbalance** | The IBM HR Analytics dataset has class imbalance, with approximately 16% employees having left. Verify the actual distribution after loading the dataset. |
| **Evaluation Metrics** | Use precision, recall, and F1-score rather than accuracy alone. |
| **Imbalance Handling** | Mention how class imbalance was handled, such as class weights or SMOTE, if actually implemented. |
| **Target Recall Disclaimer** | The 70% recall target is not guaranteed. Report actual model performance honestly. |
