import os
import re
import pandas as pd
import requests
from bs4 import BeautifulSoup

df = pd.read_csv("leads_batch2.csv")

def extract_email_from_website(url):
    if pd.isna(url) or url == "":
        return None
    
    try:
        if not url.startswith("http"):
            url = "https://" + url
        
        response = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        text = response.text
        
        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
        
        valid_emails = [e for e in emails if not any(skip in e.lower() for skip in ['.png', '.jpg', 'example.com', 'sentry', 'wixpress'])]
        
        if valid_emails:
            return valid_emails[0]
        return None
    except Exception as e:
        return None

print(f"Checking {len(df)} websites for emails...\n")

emails_found = []
for i, row in df.iterrows():
    website = row['website']
    title = row['title']
    print(f"Checking: {title} | {website}")
    
    email = extract_email_from_website(website)
    emails_found.append(email)
    
    if email:
        print(f"  Found: {email}\n")
    else:
        print(f"  No email found\n")

df['extracted_email'] = emails_found
df.to_csv("leads_batch2_with_emails.csv", index=False)

found_count = df['extracted_email'].notna().sum()
print(f"\nDone! Found emails for {found_count} out of {len(df)} leads.")
print("Saved to leads_batch2_with_emails.csv")