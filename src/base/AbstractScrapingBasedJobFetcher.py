import abc

from bs4 import BeautifulSoup

from src.base.AbstractJobFetcher import AbstractJobFetcher

"""
Base Class: ->[Fetch Jobs,Fetch JDs, CollateThemTogether, PushToDB]
        WebScrapping
        APIBased
"""


class AbstractScrapingBasedJobFetcher(AbstractJobFetcher):

    def __init__(self, url):
        super().__init__(url)

    @abc.abstractmethod
    def extract_job_id(self, data):
        pass

    @abc.abstractmethod
    def fetch_jobs(self, job_type, location, experience):
        pass


    @abc.abstractmethod
    def fetch_job_description(self, link):
        pass

    @abc.abstractmethod
    def extract_job_title(self, text):
        pass

    @abc.abstractmethod
    def extract_company_name(self, text):
        pass

    @abc.abstractmethod
    def extract_company_logo(self, text):
        pass

    @abc.abstractmethod
    def extract_jd_link(self, text):
        pass

    @abc.abstractmethod
    def extract_job_type(self, text):
        pass

    @abc.abstractmethod
    def extract_location(self, text):
        pass

    def fetch_job_listing_page_text(self, url, params, headers):
        response = self.make_get_request_with_tor(url, headers,
                                                  params)
        return BeautifulSoup(response.text, 'html.parser')

    def extract_text(self, element_type, element_class, soup):
        element = soup.find(element_type, class_=element_class)
        return element.get_text(strip=True) if element else None