import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# Set style
sns.set_theme(style="whitegrid")

# Load dataset
df = pd.read_csv('projects/02-job-market-analysis/data/it_jobs_market.csv')

# 1. Plot Average Salary by Job Title
avg_salary = df.groupby('Job_Title')['Salary_USD'].mean().reset_index()
avg_salary = avg_salary.sort_values(by='Salary_USD', ascending=True)

plt.figure(figsize=(10, 5))
sns.barplot(data=avg_salary, x='Salary_USD', y='Job_Title', palette='viridis')
plt.title('Average Salary by IT / Data Role (USD)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Average Salary ($)', fontsize=11)
plt.ylabel('Job Title', fontsize=11)
plt.tight_layout()
plt.savefig('projects/02-job-market-analysis/screenshots/avg_salary_by_role.png', dpi=300)
plt.close()

# 2. Plot Top Tech Skills
all_skills = []
for skills_str in df['Key_Skills'].dropna():
    split_skills = [skill.strip() for skill in skills_str.split(',')]
    all_skills.extend(split_skills)

skill_counts = Counter(all_skills).most_common(10)
df_skills = pd.DataFrame(skill_counts, columns=['Skill', 'Count'])

plt.figure(figsize=(10, 5))
sns.barplot(data=df_skills, x='Count', y='Skill', palette='mako')
plt.title('Top 10 Most Demanded Tech Skills', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Mentions in Job Postings', fontsize=11)
plt.ylabel('Technology / Skill', fontsize=11)
plt.tight_layout()
plt.savefig('projects/02-job-market-analysis/screenshots/top_tech_skills.png', dpi=300)
plt.close()

print("Successfully generated Project 2 visualization charts!")