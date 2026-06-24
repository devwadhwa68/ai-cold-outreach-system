import pandas as pd

batch3 = pd.read_csv('leads_batch3_with_emails.csv')
batch3_valid = batch3[batch3['extracted_email'].notna()].copy()
batch3_valid = batch3_valid.rename(columns={'title': 'Company Name', 'extracted_email': 'Email'})
batch3_valid['First Name'] = 'Team'

new_leads = batch3_valid[['First Name', 'Company Name', 'Email']]

old_leads = pd.read_csv('leads.csv')
combined = pd.concat([old_leads, new_leads], ignore_index=True)
combined.to_csv('leads.csv', index=False)
print(f'Total leads now: {len(combined)}')