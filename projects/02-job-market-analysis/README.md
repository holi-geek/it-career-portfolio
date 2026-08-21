# Project 02: IT Job Market Intelligence

## Overview
A data analysis and text-parsing pipeline designed to ingest IT job postings, extract in-demand technology stacks, evaluate compensation across roles, and provide data-backed insights for career positioning.

## Business Problem
Job seekers often waste time learning random tools without market validation. This project answers:
- Which tech roles command the highest average compensation?
- What specific programming languages, frameworks, and data tools appear most frequently in job descriptions?
- How are hybrid and remote opportunities distributed across regions?

## Dataset & Architecture
- **Source:** Synthetic IT employment dataset (1,200 records).
- **Tech Stack:** Python, Pandas, Matplotlib, Seaborn, Collections.
- **Pipeline:** Raw CSV Ingestion → Text Splitting & Token Frequency Counting → Groupby Aggregations → Automated Chart Generation.

## Key Insights & Findings
- **Top Compensation:** AI Engineer and AI Automation Developer roles lead in average salary packaging.
- **Core Tooling Demand:** Python, SQL, and database management tools form the baseline foundation across multiple tiers.
- **Location Trends:** Strong presence of remote and hybrid postings supporting flexible engineering environments.

## Visualizations
### Average Salary by Role
![Salary by Role](screenshots/avg_salary_by_role.png)

### Top 10 Tech Skills
![Top Skills](screenshots/top_tech_skills.png)

## How to Run
1. Install dependencies: `pip install pandas matplotlib seaborn`
2. Generate job dataset: `python generate_jobs_data.py`
3. Run analysis: `python src/job_analysis.py`
4. Generate charts: `python src/job_visualize.py`