import requests
import time
import json
import re
from bs4 import BeautifulSoup

url = 'https://remoteok.com/remote-jobs.json'
if not url.startswith('http'):
    link = "https://remoteok.com" + url
else:
    link = url

keywords = [k.strip().lower() for k in input("Enter keywords (comma separated): ").split(",")]


if not keywords or keywords == ['']:
    print("Invalid keyword")
    exit()
else:
    print(f'Keyword used: {keywords}')

headers = {
    'User-Agent': "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
if response.status_code != 200:
    print(f"Error: Unable to fetch data (Status Code: {response.status_code})")
    exit()

try:
    data = response.json()  # JSON feed
except json.JSONDecodeError:
    print("Error: Failed to parse JSON response.")
    exit()

if not data or len(data) <= 1:
    print('No jobs found.')
    exit()

jobs = data[1:]  # Skip the first item (metadata)
jobs_scanned = len(jobs)

all_jobs = []

total_job = 0
for job in jobs:
    title = job.get('position', 'Not Provided')
    raw_description = job.get('description', 'Not Provided')
    clean_description = BeautifulSoup(raw_description, 'html.parser').get_text(
    separator=" ",
    strip=True
    )

    desc_lower = clean_description.lower()

    if not any(k in desc_lower for k in keywords):
        continue
    
    company = job.get('company', 'Not Provided')
    location = job.get('location', 'Not Provided')
    # Extract salary from description if present
    description = job.get('description', '')
    match = re.search(r'\$\d+[kK]?', description)
    salary = match.group(0) if match else "Not Provided"
    link = job['url']

    job_data = {
        'title': title,
        'description': clean_description,
        'company': company,
        'location': location,
        'Salary': salary,
        'link': link
    }
    all_jobs.append(job_data)
    time.sleep(4)
    total_job += 1


with open('job.json', 'w', encoding='utf-8') as f:
        json.dump(all_jobs, f, indent=4, ensure_ascii=False)
        print('---Job data save in the file successfully---\n')

print(f'Jobs matched: {total_job}')
print(f'Total Jobs: {jobs_scanned}')
