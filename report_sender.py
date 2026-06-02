import pandas as pd
import smtplib
from email.mime.text import MIMEText

 #Configuration for email sending// Replace with your email and app password
EMAIL = "your email here"
APP_PASSWORD = "your app password here"

def generate_report(csv_path):
    csv_path = csv_path.strip("'\"")
    df = pd.read_csv(csv_path)
    report = f"Total rows: {len(df)}\n\n"
    report += f"Columns: {', '.join(df.columns)}\n\n"
    report += f"Summary:\n{df.describe().to_string()}"
    return report

def send_report(report):
    msg = MIMEText(report)
    msg["Subject"] = "Automated Daily Report"
    msg["From"] = EMAIL
    msg["To"] = EMAIL
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL, APP_PASSWORD)
        server.send_message(msg)
    print("Report sent!")

    
path = input("CSV path: ").strip()
report = generate_report(path)
print(report)
send_report(report)