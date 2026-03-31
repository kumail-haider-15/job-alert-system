from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker


engine = create_engine("sqlite:///jobs_database.db", echo=False)
Base = declarative_base()
Session = sessionmaker(bind=engine)


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    company = Column(String, nullable=False)
    location = Column(String, nullable=False)
    link = Column(String, nullable=False)
    jk = Column(String, nullable=False, unique=True)
    source = Column(String, nullable=False)


Base.metadata.create_all(engine)


def filter_jobs(jobs_data):
    session = Session()
    existing_jks = set(job.jk for job in session.query(Job.jk).all())
    filtered_jobs_data = []
    count = 0

    if not existing_jks:
        filtered_jobs_data = jobs_data
        return filtered_jobs_data

    if existing_jks:
        for jobs in jobs_data:
            count += 1
            print(f"Checking {count} job")
            if jobs['jk'] not in existing_jks:
                filtered_jobs_data.append(jobs)
        return filtered_jobs_data

    return None


def save_jobs(jobs_data):
    session = Session()
    count_jobs = 0
    details = ''
    # save data in order from old to latest
    for job in jobs_data[::-1]:
        count_jobs += 1
        details += f"Title: {job['title']}\nCompany: {job['company']}\nLocation: {job['location']}\nLink: {job['link']}\nSource: {job['source']}\n\n"
        new_job = Job(
            title=job["title"],
            company=job["company"],
            location=job["location"],
            link=job["link"],
            jk=job['jk'],
            source=job["source"]
        )
        session.add(new_job)
        session.commit()

    session.close()
    print("Jobs added successfully!")

    final_msg = {
        "subject": f"{count_jobs} jobs found!",
        "message": details
    }
    return final_msg