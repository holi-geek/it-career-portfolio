import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

titles = [
    "Data Analyst", "Junior Python Developer", "BI Analyst", 
    "AI Automation Developer", "Full-Stack Web Developer", "AI Engineer"
]

companies = ["TechCorp Africa", "Nairobi Data Solutions", "Savannah Systems", "Apex Innovations", "CloudPeak Labs", "Venture Digital"]

locations = ["Nairobi (Hybrid)", "Remote", "Mombasa", "Eldoret", "Kisumu"]

tech_stacks = {
    "Data Analyst": ["Python, SQL, Power BI, Excel", "SQL, Excel, Tableau", "Python, Pandas, SQL"],
    "Junior Python Developer": ["Python, Git, PostgreSQL, FastAPI", "Python, Flask, SQLite", "Python, Django, MySQL"],
    "BI Analyst": ["Power BI, SQL, Excel", "Tableau, SQL, Python", "Power BI, Advanced Excel"],
    "AI Automation Developer": ["Python, Make.com, LLM APIs, Zapier", "Python, FastAPI, LangChain", "Make.com, Airtable, OpenAI API"],
    "Full-Stack Web Developer": ["React, TypeScript, Node.js, PostgreSQL", "PHP, MySQL, WordPress", "React, Tailwind, FastAPI, PostgreSQL"],
    "AI Engineer": ["Python, PyTorch, LangChain, OpenAI API, FastAPI", "Python, Vector DBs, LlamaIndex, PostgreSQL"]
}

salaries = {
    "Data Analyst": (60000, 110000),
    "Junior Python Developer": (70000, 130000),
    "BI Analyst": (65000, 120000),
    "AI Automation Developer": (80000, 150000),
    "Full-Stack Web Developer": (75000, 140000),
    "AI Engineer": (120000, 220000)
}

data = []
start_date = datetime(2026, 1, 1)

for i in range(1, 1201):
    job_id = f"JOB-{2000 + i}"
    title = np.random.choice(titles)
    company = np.random.choice(companies)
    location = np.random.choice(locations)
    skills = np.random.choice(tech_stacks[title])
    min_sal, max_sal = salaries[title]
    salary = int(np.random.randint(min_sal, max_sal))
    posted_date = start_date + timedelta(days=int(np.random.randint(0, 200)))

    data.append([job_id, title, company, location, skills, salary, posted_date.strftime('%Y-%m-%d')])

df = pd.DataFrame(data, columns=['Job_ID', 'Job_Title', 'Company', 'Location', 'Key_Skills', 'Salary_USD', 'Posted_Date'])
df.to_csv('projects/02-job-market-analysis/data/it_jobs_market.csv', index=False)
print("Successfully generated it_jobs_market.csv with 1,200 job records!")