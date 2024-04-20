import pandas as pd

from src.JobSources import JobSources, job_sources

sources = [JobSources.LINKEDIN]
base_url = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"


def convert_to_excel(job_listings):
    df = pd.DataFrame(job_listings)
    df.to_excel('output.xlsx', index=False)


if __name__ == '__main__':
    job_listings = []
    for source in sources:
        job_listings.extend(job_sources[source].fetch_jobs(job_type="SDE",
                                                           location={
                                                               "name": "Bengaluru",
                                                               "id": 2
                                                           },
                                                           experience=2,
                                                           url=base_url))
        convert_to_excel(job_listings)
