import re

from bs4 import BeautifulSoup

from src.base.AbstractScrapingBasedJobFetcher import AbstractScrapingBasedJobFetcher
from src.base.ProxyService import get_proxy


class LinkedinScrapingBasedJobFetcher(AbstractScrapingBasedJobFetcher):

    def __init__(self, url):
        super().__init__(url)

    def extract_job_id(self, data):
        job_link = self.extract_jd_link(data)
        match = re.search(r"-([0-9]+)\?", job_link)
        return match.group(1) if match else None

    def fetch_jobs(self, job_type, location, experience):
        self.proxies = get_proxy()
        headers = {
            'authority': 'www.linkedin.com',
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,'
                      'application/signed-exchange;v=b3;q=0.9',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.150 Safari/537.36'
        }
        experience_level = get_experience_level(experience)
        soup = self.fetch_job_listing_page_text(self.url,
                                                {
                                                    "keywords": job_type,
                                                    "location": location['city'],
                                                    "f_E": experience_level,
                                                    "f_TPR": 'r86400',
                                                    "start": 0 if experience == "INTERNSHIP" else 25 * ((experience % 3) + 1)
                                                },
                                                headers
                                                )
        job_listings = []
        for job_card in soup.find_all('div', class_='base-search-card--link'):
            job_title = self.extract_job_title(job_card)
            company_name = self.extract_company_name(job_card)
            company_logo = self.extract_company_logo(job_card)
            jd_link = self.extract_jd_link(job_card)
            job_type = self.extract_job_type(job_type)
            location_id = self.extract_location(location)
            job_listings.append({
                "job_type": job_type,
                "jd_link": jd_link,
                "company_logo": company_logo,
                "job_title": job_title,
                "company_name": company_name,
                "location": location_id,
                "requested_yoe": experience,
                "platform": "LINKEDIN",
                "job_id": self.extract_job_id(job_card)
            })

        return job_listings

    def fetch_job_description(self, link):
        self.proxies = get_proxy()
        headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
        }
        response = self.make_get_request_with_tor(link, headers, {})
        return get_job_description_linkedin(response.text)

    def extract_job_title(self, job_card):
        return self.extract_text('h3', 'base-search-card__title', job_card)

    def extract_company_name(self, job_card):
        return self.extract_text('h4', 'base-search-card__subtitle', job_card)

    def extract_company_logo(self, job_card):
        return get_company_logo_link('img', "artdeco-entity-image", job_card)

    def extract_jd_link(self, job_card):
        return job_card.find('a')['href']

    def extract_job_type(self, job_type):
        return job_type

    def extract_location(self, location):
        return location['id']


def get_company_logo_link(element_type, element_class, soup):
    element = soup.find(element_type, class_=element_class)
    return element['data-delayed-url'] if element else None


def get_job_description_linkedin(res_text):
    soup = BeautifulSoup(res_text, 'html.parser')
    target_div = soup.find('div', class_='decorated-job-posting__details')
    text_content = target_div.get_text(separator='\n', strip=True)
    return text_content


def get_experience_level(experience_level):
    if experience_level == "INTERNSHIP":
        return "Internship"
    if experience_level <= 2:
        return "Entry Level"
    if experience_level <= 5:
        return "Associate"
    if experience_level <= 7:
        return "Mid Senior"
    pass
