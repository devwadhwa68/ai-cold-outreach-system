import os
import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

os.environ["GROQ_API_KEY"] = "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"

GMAIL = "devwadhwafeb@gmail.com"
APP_PASSWORD = "adeljdcrecaphbvl"

llm = ChatGroq(model="llama-3.3-70b-versatile")
df = pd.read_csv("leads.csv")

def generate_email(first_name, company):
    prompt = f"""Write a cold email for a real estate agency owner.

Name: {first_name}
Agency: {company}

Use this exact structure and tone, just personalize the name and agency name naturally:

Subject: Your leads are going cold — here's the fix

Hi {first_name},

I noticed {company} is active in Gurgaon's property market — you're probably getting 50-100 leads daily from portals like 99acres and MagicBricks.

But here's the problem most agencies face — by the time your team manually follows up, the lead has already spoken to 3 other agents.

I've built an AI system that:
→ Sends automatic WhatsApp/Email the moment a lead comes in
→ Saves every lead in a CRM with AI-written follow up notes
→ Gives you a weekly report of hot vs cold leads

Takes 48 hours to set up. Zero manual work after that.

Would you be open to a 15-minute demo this week?

Best,
Dev Wadhwa
AI Automation Specialist
+91 7011979662

Return ONLY the email text in this exact format, with subject line included."""
    
    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content

def send_email(to_email, subject, body):
    msg = MIMEMultipart()
    msg['From'] = GMAIL
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(GMAIL, APP_PASSWORD)
        server.send_message(msg)
    print(f"Email sent to {to_email}!")

print("Generating and sending personalized real estate outreach emails...\n")
for i, row in df.iterrows():
    name = row['First Name']
    company = row['Company Name']
    email = row['Email']
    
    print(f"Processing: {name} | {company}")
    content = generate_email(name, company)
    
    lines = content.split('\n')
    subject = lines[0].replace('Subject:', '').strip()
    body = '\n'.join(lines[1:]).strip()
    
    send_email(email, subject, body)
    print(f"Done!\n")

print("All emails sent!")