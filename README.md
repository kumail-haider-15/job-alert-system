# Job Alert System

A Python-based job alert system that scrapes job listings from Indeed, stores them in a database, and sends email notifications when new jobs are found.

## 🚀 Features

- Scrapes job listings using Selenium
- Parses job data using BeautifulSoup
- Stores jobs in a SQLite database using SQLAlchemy
- Detects and filters duplicate jobs using unique job key (`jk`)
- Sends email alerts for new job postings
- Modular project structure for better organization

## 🛠️ Tech Stack

- Python
- Selenium (browser automation)
- BeautifulSoup (HTML parsing)
- SQLAlchemy (database ORM)
- SQLite (database)
- smtplib (email sending)

## 📂 Project Structure


project/
│
├── main.py # Entry point of the application
├── scraper.py # Handles job scraping and data extraction
├── database.py # Manages database operations
├── email_alert.py # Handles email notifications
├── requirements.txt
└── README.md


## 📦 How It Works

1. Scrapes job listings from Indeed using Selenium
2. Extracts relevant data (title, company, location, link)
3. Checks database for existing jobs using unique `jk` value
4. Stores only new jobs in the database
5. Sends email alerts with job details

## 📧 Email Content

Each email alert includes:
- Job Title
- Company Name
- Location
- Job Link
- Source: Indeed

## ⚠️ Limitations

- Cloudflare protection may block scraping due to bot detection
- Requires manual verification (checkbox) in some cases
- No proxy rotation implemented
- Scraper stability depends on external website behavior

## 📚 What I Learned

- Web scraping using Selenium and BeautifulSoup
- Database handling with SQLAlchemy
- Avoiding duplicate data using unique identifiers
- Sending automated emails using smtplib
- Challenges of scraping modern websites with anti-bot protection

## 🔮 Future Improvements

- Implement proxy rotation to reduce blocking
- Add retry and error handling mechanisms
- Use APIs instead of scraping where possible
- Automate scheduling (e.g., run periodically)
- Improve scalability and performance
- Add multiple users using relational database

## ⚠️ Disclaimer

This project is for educational purposes only. Scraping websites may violate their terms of service.