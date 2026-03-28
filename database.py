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
    last_job = session.query(Job).order_by(Job.id.desc()).first()
    count_jobs = 0
    details = ''

    if first_job is None:

        for job in jobs_data:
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

    with open("database_state.txt", "r") as file:
        state = file.read()

    if first_job is not None and state == 0:

        for job in jobs_data:

            if first_job is not None:
                if get_url_jk(first_job.link) == get_url_jk(job['link']):
                    print("No new jobs found!")
                    return 1

            with open("database_state.txt", "w") as file:
                file.write("1")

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

    if first_job is not None and state == 1:

        for job in jobs_data:

            if first_job is not None:
                if get_url_jk(first_job.link) == get_url_jk(job['link']):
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

    final_msg = {
        "subject": f"{count_jobs} jobs found!",
        "message": details
    }
    return final_msg