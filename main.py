from scraper import Scraper
from database import save_jobs, filter_jobs
from email_alert import send_email

scraper = Scraper(job="Python Developer", location="Punjab, Pakistan")
jobs_data = scraper.scrape_indeed()
filtered_jobs_data = filter_jobs(jobs_data)

msg = {}
if filtered_jobs_data:
    msg = save_jobs(filtered_jobs_data)

if msg:
    send_email(final_msg=msg)

print(jobs_data)