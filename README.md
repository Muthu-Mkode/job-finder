# Job Finder

A fully automated Python script designed to query the Adzuna API for specific developer roles, format the results into a clean HTML table, and dispatch a daily email digest directly to a specified inbox. 

Built with cloud deployment in mind, this script utilizes environment variables for secure credential management and fallback logic to expand search parameters if the job market is slow.

## Technical Features
* **Automated API Polling:** Interfaces with the Adzuna API to pull targeted job listings based on role, location, and experience level.
* **Smart Fallback Logic:** Defaults to fetching fresh jobs (last 7 days), but automatically expands the search radius to 30 days if no recent postings exist.
* **HTML Email Generation:** Transforms raw JSON API responses into a highly readable, styled HTML table delivered via SMTP.
* **Secure Secrets Management:** Implements `python-dotenv` to isolate API keys and App Passwords from the codebase, ensuring safe public hosting.

## Tech Stack
* **Language:** Python 3.x
* **Libraries:** `requests`, `smtplib`, `python-dotenv`
* **Infrastructure:** Designed for automated scheduling via Cron jobs on cloud platforms like PythonAnywhere.

## Installation and Setup

1. Clone the repository:
```bash
git clone https://github.com/Muthu-Mkode/job-finder.git
cd job-finder
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```


3. Configure Environment Variables:
Create a `.env` file in the root directory and add your credentials. Do not commit this file to version control.

**Important Credential Instructions:**

* **Adzuna API Keys:** You must register for a free developer account on the Adzuna developer portal to generate your unique Application ID and Key.
* **Email Password:** If you are using a Gmail account as your sender, your standard login password will not work due to SMTP security restrictions. You must navigate to your Google Account security settings, enable 2-Step Verification, and generate a dedicated 16-character "App Password" to use in this script.

```env
ADZUNA_APP_ID=your_adzuna_id
ADZUNA_APP_KEY=your_adzuna_key
EMAIL_ADDRESS=your_sender_email@gmail.com
EMAIL_PASSWORD=your_google_app_password
```


4. Customize Search Parameters:
Open `main.py` and modify the global variables at the top of the file to match your target role, location, and experience level:

```python
SEARCH_ROLE = "python developer"
SEARCH_LOCATION = "chennai"
SEARCH_EXPERIENCE_YEARS = 0
```

5. Run the script:

```bash
python main.py
```



## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
