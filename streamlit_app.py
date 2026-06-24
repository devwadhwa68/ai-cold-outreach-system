import streamlit as st
import pandas as pd
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

# ---------- SETTINGS ----------

os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]

GMAIL = "devwadhwafeb@gmail.com"
APP_PASSWORD = st.secrets["APP_PASSWORD"]

llm = ChatGroq(model="llama-3.3-70b-versatile")

# ---------- FUNCTIONS ----------

def generate_email(company):
    prompt = f"""Write a cold email for a real estate agency owner.

Agency: {company}

Use this exact structure and tone:

Subject: Your leads are going cold — here's the fix

Hi there,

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

Return ONLY the email text in this format with subject included.
"""

    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content


def send_email(to_email, subject, body):
    msg = MIMEMultipart()
    msg["From"] = GMAIL
    msg["To"] = to_email
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(GMAIL, APP_PASSWORD)
        server.send_message(msg)

# ---------- UI ----------

st.title("AI Cold Outreach System")

uploaded_file = st.file_uploader(
    "Upload CSV With Emails",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.success(f"{len(df)} leads loaded successfully!")
    st.dataframe(df.head())

    if st.button("Send Emails"):

        progress = st.progress(0)

        sent_count = 0

        for i, row in df.iterrows():

            company = row["title"]
            email = row["extracted_email"]

            if pd.isna(email):
                continue

            content = generate_email(company)

            lines = content.split("\n")
            subject = lines[0].replace("Subject:", "").strip()
            body = "\n".join(lines[1:]).strip()

            send_email(email, subject, body)

            sent_count += 1

            st.write(f"✅ Sent to {email}")

            progress.progress((i + 1) / len(df))

        st.success(f"🎉 Done! {sent_count} emails sent.")