import pandas as pd
from collections import Counter

# Load dataset
df = pd.read_csv('projects/02-job-market-analysis/data/it_jobs_market.csv')

print("=== IT JOB MARKET DATASET SUMMARY ===")
print(f"Total Job Listings Analyzed: {len(df)}")
print(f"Unique Job Titles: {df['Job_Title'].nunique()}")

print("\n=== 1. AVERAGE SALARY BY JOB TITLE ===")
avg_salary = df.groupby('Job_Title')['Salary_USD'].mean().reset_index()
avg_salary['Salary_USD'] = avg_salary['Salary_USD'].round(2)
avg_salary = avg_salary.sort_values(by='Salary_USD', ascending=False)
print(avg_salary.to_string(index=False))

print("\n=== 2. TOP DEMANDED TECH SKILLS ===")
# Split comma-separated skills and flatten the list
all_skills = []
for skills_str in df['Key_Skills'].dropna():
    # Split by comma and strip whitespace
    split_skills = [skill.strip() for skill in skills_str.split(',')]
    all_skills.extend(split_skills)

skill_counts = Counter(all_skills)
for skill, count in skill_counts.most_common(10):
    print(f"- {skill}: {count} mentions")

print("\n=== 3. JOB POSTINGS BY LOCATION ===")
location_counts = df['Location'].value_counts().reset_index()
location_counts.columns = ['Location', 'Count']
print(location_counts.to_string(index=False))