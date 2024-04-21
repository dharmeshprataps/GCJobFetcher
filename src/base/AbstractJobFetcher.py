import abc
import random
import time

import requests

from src import TorProxyConfiguration
from src.base.ProxyService import get_proxy


class AbstractJobFetcher(abc.ABC):
    def __init__(self, url, proxy_from="DEFAULT"):
        self.proxy_from = proxy_from
        self.proxies = get_proxy(proxy_from)
        self.url = url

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
    def extract_job_id(self, data):
        pass

    @abc.abstractmethod
    def extract_job_type(self, text):
        pass

    @abc.abstractmethod
    def extract_location(self, text):
        pass

    def change_tor_ip_address(self):
        TorProxyConfiguration.change_tor_ip_address("HellO@WorlD")
        time.sleep(5)
        pass

    def make_get_request_without_tor(self, url, headers, params):
        is_successful = False
        unsuccessful_count = 0
        response = None
        while not is_successful:
            unsuccessful_count += 1
            if unsuccessful_count % 10 == 0:
                time.sleep(20)

            if unsuccessful_count % 15 == 0:
                AbstractJobFetcher.log(
                    f"Too many failures sleeping for 40 sec, for {url}, {params}, {headers}")
                time.sleep(40)

            try:
                response = requests.request("GET", url, params=params, headers=headers)

                if response.status_code == 200:
                    is_successful = True
            except Exception:
                continue

        return response

    def make_get_request_with_tor(self, url, headers, params):
        if random.randint(0, 20) == 15:
            self.change_tor_ip_address()

        is_successful = False
        unsuccessful_count = 0
        response = None
        while not is_successful:
            unsuccessful_count += 1
            if unsuccessful_count % 10 == 0:
                self.change_tor_ip_address()

            if unsuccessful_count % 15 == 0:
                self.proxies = get_proxy(self.proxy_from)
                AbstractJobFetcher.log(
                    f"Too many failures sleeping for 40 sec, for {url}, {params}, {headers}")
                time.sleep(40)

            try:
                response = requests.request("GET", url, params=params, headers=headers, proxies=self.proxies,
                                            timeout=10)

                if response.status_code == 200:
                    is_successful = True
            except Exception:
                continue

        return response

    @staticmethod
    def log(statement):
        print(statement)
