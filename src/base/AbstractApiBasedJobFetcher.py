import abc
from abc import ABC

import requests

from src.base.AbstractJobFetcher import AbstractJobFetcher


class AbstractApiBasedJobFetcher(AbstractJobFetcher, ABC):
    def __init__(self, api_endpoint):
        self.api_endpoint = api_endpoint

    @abc.abstractmethod
    def fetch_jobs(self, job_type, location, experience, url):
        pass

    @abc.abstractmethod
    def fetch_job_description(self, link):
        pass
