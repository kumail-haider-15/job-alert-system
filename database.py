# Import SQLAlchemy components for database ORM functionality
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# Create SQLite database engine (echo=False suppresses SQL query logging)
engine = create_engine("sqlite:///jobs_database.db", echo=False)
# Create declarative base for ORM model definitions
Base = declarative_base()
# Create session factory for database connections
Session = sessionmaker(bind=engine)


# Define Job model representing the database table structure
class Job(Base):
    __tablename__ = "jobs"

    # Primary key: auto-incremented unique identifier
    id = Column(Integer, primary_key=True)
    # Job title (required field)
    title = Column(String, nullable=False)
    # Company name (required field)
    company = Column(String, nullable=False)
    # Job location (required field)
    location = Column(String, nullable=False)
    # Job posting link (required field)
    link = Column(String, nullable=False)
    # Job key from Indeed API (required, unique to prevent duplicates)
    jk = Column(String, nullable=False, unique=True)
    # Job source/platform (e.g., "Indeed") (required field)
    source = Column(String, nullable=False)


# Create database tables if they don't exist
Base.metadata.create_all(engine)


def filter_jobs(jobs_data):
    """
    Filter out jobs that already exist in the database to identify new job listings.
    
    Args:
        jobs_data (list): List of job dictionaries from web scraper
        
    Returns:
        list: Only the new jobs not previously saved to database
    """
    session = Session()
    # Retrieve all existing job keys (jk) from database for quick lookup
    existing_jks = set(job.jk for job in session.query(Job.jk).all())
    filtered_jobs_data = []
    count = 0

    # If database is empty, all scraped jobs are new
    if not existing_jks:
        filtered_jobs_data = jobs_data
        return filtered_jobs_data

    # Check each scraped job against existing jobs in database
    if existing_jks:
        for jobs in jobs_data:
            count += 1
            print(f"Checking {count} job")
            # Only keep jobs that haven't been saved before
            if jobs['jk'] not in existing_jks:
                filtered_jobs_data.append(jobs)
        return filtered_jobs_data

    return None


def save_jobs(jobs_data):
    """
    Save filtered job listings to the database and format them for email notification.
    
    Args:
        jobs_data (list): List of new job dictionaries to be saved
        
    Returns:
        dict: Email notification containing subject line and formatted job details
    """
    session = Session()
    count_jobs = 0
    details = ''

    # Iterate through jobs in reverse order (oldest to latest for chronological display)
    for job in jobs_data[::-1]:
        count_jobs += 1
        # Format each job's details as readable text for email message
        details += f"Title: {job['title']}\nCompany: {job['company']}\nLocation: {job['location']}\nLink: {job['link']}\nSource: {job['source']}\n\n"

        # Create new Job database record from scraped data
        new_job = Job(
            title=job["title"],
            company=job["company"],
            location=job["location"],
            link=job["link"],
            jk=job['jk'],
            source=job["source"]
        )
        # Add job to session and commit to database immediately
        session.add(new_job)
        session.commit()

    session.close()
    print("Jobs added successfully!")

    # Format final message dictionary for email notification
    final_msg = {
        "subject": f"{count_jobs} jobs found!",
        "message": details
    }
    return final_msg