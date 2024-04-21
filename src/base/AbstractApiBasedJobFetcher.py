import abc
from abc import ABC

from src.base.AbstractJobFetcher import AbstractJobFetcher


class AbstractApiBasedJobFetcher(AbstractJobFetcher, ABC):
    def __init__(self, url, proxy_from="DEFAULT"):
        super().__init__(url, proxy_from)
        self.url = url

    @abc.abstractmethod
    def fetch_jobs(self, job_type, location, experience):
        pass

    @abc.abstractmethod
    def fetch_job_description(self, link):
        pass

    @abc.abstractmethod
    def extract_job_title(self, data):
        pass

    @abc.abstractmethod
    def extract_company_name(self, data):
        pass

    @abc.abstractmethod
    def extract_company_logo(self, data):
        pass

    @abc.abstractmethod
    def extract_jd_link(self, data):
        pass

    @abc.abstractmethod
    def extract_job_type(self, data):
        pass

    @abc.abstractmethod
    def extract_location(self, data):
        pass
