from scraper import Scraper
from database import filter_and_save_jobs
from email_alert import send_email

scraper = Scraper(job="Python Developer", location="Punjab, Pakistan")
jobs_data = scraper.scrape_indeed()
msg = filter_and_save_jobs(jobs_data)

if msg:
    send_email(final_msg=msg)

print(jobs_data)

# scraper.scrape_glassdoor()