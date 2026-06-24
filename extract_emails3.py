import os
import re
import pandas as pd
import requests

df = pd.read_csv('leads_batch3.csv')

def extract_email(url):
    if pd.isna(url) or url == '':
        return None
    try:
        if not url.startswith('http'):
            url = 'https://' + url
        r = requests.get(url, timeout=8, headers={'User-Agent': 'Mozilla/5.0'})
        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', r.text)
        valid = [e for e in emails if not any(s in e.lower() for s in ['.png','.jpg','example.com','sentry','wixpress'])]
        return valid[0] if valid else None
    except:
        return None

print(f'Checking {len(df)} websites...')
results = []
for i, row in df.iterrows():
    email = extract_email(row['website'])
    results.append(email)
    print(f"{row['title']}: {email if email else 'not found'}")

df['extracted_email'] = results
df.to_csv('leads_batch3_with_emails.csv', index=False)
found = df['extracted_email'].notna().sum()
print(f'\nDone! Found {found} out of {len(df)} emails.')