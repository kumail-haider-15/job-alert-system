# Import required modules for job scraping, database operations, and email notifications
from scraper import Scraper
from database import save_jobs, filter_jobs
from email_alert import send_email

# Initialize the scraper with the job title and location to search for
scraper = Scraper(job="Python Developer", location="Punjab, Pakistan")

# Scrape job listings from Indeed
jobs_data = scraper.scrape_indeed()

# Filter out jobs that are already in the database to get only new jobs
filtered_jobs_data = filter_jobs(jobs_data)

# Initialize message dictionary
msg = {}

# If there are new jobs, save them to the database and get notification message
if filtered_jobs_data:
    msg = save_jobs(filtered_jobs_data)

# Send email notification if new jobs were found and saved
if msg:
    send_email(final_msg=msg)