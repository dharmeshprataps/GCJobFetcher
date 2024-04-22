import pandas as pd

from src.Sources import JobSources, job_sources, AnalyserSources, analyser_sources
import concurrent.futures

from src.base.JobServerIntegration import push_jobs_to_server, get_locations

sources_fetch_job = [JobSources.LINKEDIN, JobSources.NAUKRI]
source_analyse_llm = AnalyserSources.GEMINI
fetched_jobs = set()

base_url = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"


# TODO No need for making excel anymore can still create for safety
def convert_to_excel(elements, name):
    df = pd.DataFrame(elements)
    df.to_excel(f'{name}.xlsx', index=False)


def process_url(job_listing, job_source):
    if f"{job_listing['platform']}_{job_listing['job_id']}" not in fetched_jobs:
        fetched_jobs.add(f"{job_listing['platform']}_{job_listing['job_id']}")
    else:
        print(f"Skipped {job_listing['platform']}_{job_listing['job_id']}")
        return None
    url = job_listing["jd_link"]
    text = job_source.fetch_job_description(url)
    analyser_source = analyser_sources[source_analyse_llm]
    analysed_json = analyser_source.generate_jd_analysis(text)
    job_listing.update(analysed_json)
    # TODO add push jobs to DB here, please test what is getting pushed up to server
    push_jobs_to_server(job_listing)
    return job_listing


if __name__ == '__main__':

    analysed_job_listing = []

    locations = get_locations()
    experiences = ["INTERNSHIP", 0, 1, 2, 3, 4, 5, 6]
    job_types = ["SDE", "Data Scientist", "App Developer", "Web Developer", "Data Analyst"]
    for source in sources_fetch_job:
        job_listings = []
        job_source = job_sources[source]
        if job_source is None:
            print(f"job source not found for source {source}")
            continue
        for job_type in job_types:
            for location in locations:
                for experience in experiences:
                    print(job_type, location['city'], experience)
                    job_listings.extend(job_source.fetch_jobs(job_type=job_type,
                                                              location=location,
                                                              experience=experience))
                    convert_to_excel(job_listings, f"output{source.__str__()}")

                    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
                        futures = [executor.submit(process_url, job_listing, job_source) for job_listing in
                                   job_listings]

                        for future in concurrent.futures.as_completed(futures):
                            result = future.result()
                            if result:
                                analysed_job_listing.append(result)

    convert_to_excel(analysed_job_listing, f"output1")
