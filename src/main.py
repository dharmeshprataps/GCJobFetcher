import pandas as pd

from src.Sources import JobSources, job_sources, AnalyserSources, analyser_sources
import concurrent.futures

sources_fetch_job = [JobSources.LINKEDIN, JobSources.NAUKRI]
source_analyse_llm = AnalyserSources.GEMINI

base_url = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"


# TODO No need for making excel anymore can still create for safety
def convert_to_excel(elements, name):
    df = pd.DataFrame(elements)
    df.to_excel(f'{name}.xlsx', index=False)


def push_job_to_db():

    pass


def process_url(job_listing, job_source):
    print(job_listing['job_id'], "->", job_listing['platform'])
    url = job_listing["jd_link"]
    text = job_source.fetch_job_description(url)
    analyser_source = analyser_sources[source_analyse_llm]
    analysed_json = analyser_source.generate_jd_analysis(text)
    job_listing.update(analysed_json)
    # TODO add push jobs to DB here, please test what is getting pushed up to server
    push_job_to_db()
    return job_listing


if __name__ == '__main__':

    analysed_job_listing = []

    for source in sources_fetch_job:
        print("start")
        job_listings = []
        job_source = job_sources[source]
        if job_source is None:
            print(f"job source not found for source {source}")
            continue
        # TODO get all keywords, locations, and experience and loop them through
        job_listings.extend(job_source.fetch_jobs(job_type="SDE",
                                                  location={
                                                      "name": "Bengaluru",
                                                      "id": 2
                                                  },
                                                  experience=2))
        convert_to_excel(job_listings, f"output{source.__str__()}")

        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(process_url, job_listing, job_source) for job_listing in job_listings]

            for future in concurrent.futures.as_completed(futures):
                analysed_job_listing.append(future.result())
        print("Done")

    convert_to_excel(analysed_job_listing, f"output1")
