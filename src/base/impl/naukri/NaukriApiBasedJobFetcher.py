from abc import ABC

from src.base.AbstractApiBasedJobFetcher import AbstractApiBasedJobFetcher


class NaukriApiBasedJobFetcher(AbstractApiBasedJobFetcher, ABC):
    def __init__(self, url):
        super().__init__(url, "INDIA")

    def fetch_jobs(self, job_type, location, experience):
        headers = {
            'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
            'appid': '109',
            'systemid': 'Naukri',
            'Connection': 'keep-alive',
            'User-Agent': 'PostmanRuntime/7.37.0',
            "Host": 'www.naukri.com',
            "accept": "application/json"

        }

        params = {
            'noOfResults': '20',
            'searchType': 'adv',
            'keyword': f'{job_type}',
            'sort': 'f',
            'pageNo': '1',
            'k': f'{job_type}',
            'experience': f'{experience}',
            'location': f'{location['city']}',
            'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8'
        }
        if experience == "INTERNSHIP":
            params['experience'] = 0
            params['qcinternshipDuration'] = -1

        response = self.make_get_request_without_tor(self.url, headers, params)
        jobs = response.json().get('jobDetails', [])
        job_listings = []
        for job in jobs:
            job_listings.append(
                {
                    "job_type": job_type,
                    "job_title": self.extract_job_title(job),
                    "company_name": self.extract_company_name(job),
                    "location": self.extract_location(location),
                    "jd_link": self.extract_jd_link(job),
                    "company_logo": self.extract_company_logo(job),
                    "job_id": self.extract_job_id(job),
                    "platform": "NAUKRI",
                    "requested_yoe": experience

                }
            )
        return job_listings

    def fetch_job_description(self, link):
        headers = {
            'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
            'appid': '109',
            'systemid': 'Naukri',
            'Connection': 'keep-alive',
            'User-Agent': 'PostmanRuntime/7.37.0',
            "Host": 'www.naukri.com',
            "accept": "application/json"

        }
        return self.make_get_request_without_tor(link, headers, {}).json()['jobDetails']['description']

    def extract_job_title(self, data):
        return data['title']

    def extract_company_name(self, data):
        company_name = data.get('companyName', 'Unknown Company')
        if data.get('hiringFor'):
            company_name = f'{data["hiringFor"]} hiring for {company_name}'

        return company_name

    def extract_company_logo(self, data):
        company_name = self.extract_company_name(data)
        company_name = company_name.lower()
        return f"https://static.ambitionbox.com/alpha/company/photos/logos/{'-'.join(company_name.split(' '))}.jpg"

    def extract_jd_link(self, data):
        job_id = self.extract_job_id(data)
        return f"https://www.naukri.com/jobapi/v4/job/{job_id}"

    def extract_job_type(self, data):
        pass

    def extract_location(self, data):
        return data['id']

    def extract_job_id(self, data):
        return data['jobId']
