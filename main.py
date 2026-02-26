"""
Job Finder

A Python automation script that queries the Adzuna API for specific developer roles,
formats the results into a clean HTML table, and emails a daily digest.
Designed to be deployed on cloud platforms like PythonAnywhere via cron jobs.
Utilizes environment variables for secure credential management.
"""

import os
import requests
import smtplib
from email.message import EmailMessage
import datetime
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")
MY_EMAIL = os.getenv("EMAIL_ADDRESS")
APP_PASSWORD = os.getenv("EMAIL_PASSWORD")

SEARCH_ROLE = "python developer"
SEARCH_LOCATION = "chennai"
SEARCH_EXPERIENCE_YEARS = 0


def fetch_jobs(days_back):
    """Fetches job listings from the Adzuna API based on specific criteria.

    Args:
        days_back (int): The maximum age of the job posting in days.

    Returns:
        list: A list of dictionaries containing job data.
    """
    url = "https://api.adzuna.com/v1/api/jobs/in/search/1"

    query_string = f'{SEARCH_ROLE} "{SEARCH_EXPERIENCE_YEARS} years"'
    if SEARCH_EXPERIENCE_YEARS == 0:
        query_string += ' fresher "entry level"'

    params = {
        'app_id': APP_ID,
        'app_key': APP_KEY,
        'results_per_page': 15,
        'what': query_string,
        'where': SEARCH_LOCATION,
        'max_days_old': days_back,
        'content-type': 'application/json'
    }

    try:
        response = requests.get(url, params=params)
        if response.status_code == 200:
            return response.json().get('results', [])
    except Exception as e:
        print(f"API Request Error: {e}")

    return []


def send_html_email(jobs, time_label):
    """Compiles job data into an HTML table and sends it via SMTP.

    Args:
        jobs (list): The list of parsed job dictionaries.
        time_label (str): The label indicating the search timeframe.
    """
    msg = EmailMessage()
    msg['Subject'] = f'{time_label} {SEARCH_ROLE.title()} Jobs {SEARCH_LOCATION.title()} - {datetime.date.today()}'
    msg['From'] = MY_EMAIL
    msg['To'] = MY_EMAIL

    table_rows = ""
    for j in jobs:
        date_posted = j.get('created', 'N/A')[:10]

        table_rows += f"""
        <tr>
            <td style="padding: 10px; border: 1px solid #ddd;">{j.get('title')}</td>
            <td style="padding: 10px; border: 1px solid #ddd;">{j.get('company', {{}}).get('display_name')}</td>
            <td style="padding: 10px; border: 1px solid #ddd;">{date_posted}</td>
            <td style="padding: 10px; border: 1px solid #ddd;"><a href="{j.get('redirect_url')}" style="color: #1a73e8; font-weight: bold;">View Job</a></td>
        </tr>
        """

    html_content = f"""
    <html>
    <body style="font-family: Arial, sans-serif;">
        <h2 style="color: #2c3e50;">{time_label} Digest</h2>
        <p>Found <strong>{len(jobs)}</strong> jobs matching your profile.</p>
        <table style="width: 100%; border-collapse: collapse;">
            <thead style="background-color: #2c3e50; color: white;">
                <tr>
                    <th style="padding: 10px; border: 1px solid #ddd; text-align: left;">Role</th>
                    <th style="padding: 10px; border: 1px solid #ddd; text-align: left;">Company</th>
                    <th style="padding: 10px; border: 1px solid #ddd; text-align: left;">Posted</th>
                    <th style="padding: 10px; border: 1px solid #ddd; text-align: left;">Link</th>
                </tr>
            </thead>
            <tbody>
                {table_rows}
            </tbody>
        </table>
    </body>
    </html>
    """

    msg.add_alternative(html_content, subtype='html')

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(MY_EMAIL, APP_PASSWORD)
            server.send_message(msg)
    except Exception as e:
        print(f"Email Delivery Error: {e}")


def main():
    """Main execution block with fallback logic for job age."""
    print("Initializing Job Finder...")

    jobs = fetch_jobs(7)
    time_range = "Weekly Fresh"

    if not jobs:
        print("No fresh jobs found. Expanding search to the last 30 days...")
        jobs = fetch_jobs(30)
        time_range = "Monthly Archive"

    if jobs:
        send_html_email(jobs, time_range)
        print(f"Success! Sent {time_range} email digest containing {len(jobs)} jobs.")
    else:
        print("Absolutely no jobs found in the specified region for the last month.")


if __name__ == "__main__":
    main()
