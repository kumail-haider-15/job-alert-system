from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
from urllib.parse import urlparse, parse_qs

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
    source = Column(String, nullable=False)


Base.metadata.create_all(engine)


def get_url_jk(url):
    parsed = urlparse(url)
    params = parse_qs(parsed.query)

    jk = params.get("jk", [""])[0]
    return jk


def filter_and_save_jobs(jobs_data):
    session = Session()
    first_job = session.query(Job).first()
    count_jobs = 0
    details = ''

    for job in jobs_data:

        if first_job is not None:
            if first_job.link == job['link']:
                print("No new jobs found!")
                return 1

        count_jobs += 1
        details += f"Title: {job['title']}\nCompany: {job['company']}\nLocation: {job['location']}\nLink: {job['link']}\nSource: {job['source']}\n\n"
        new_job = Job(
            title=job["title"],
            company=job["company"],
            location=job["location"],
            link=job["link"],
            source=job["source"]
        )
        session.add(new_job)
        session.commit()

    session.close()
    print("Jobs added successfully!")

    final_msg = f"Subject:{count_jobs} jobs found!\n\n{details}"
    return final_msg