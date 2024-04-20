import abc
import time

import requests

from src import TorProxyConfiguration


class AbstractJobFetcher(abc.ABC):
    def __init__(self, proxies):
        self.proxies = proxies

    @abc.abstractmethod
    def fetch_jobs(self, job_type, location, experience, url):
        pass

    @abc.abstractmethod
    def fetch_job_description(self, link):
        pass

    @staticmethod
    def change_tor_ip_address():
        TorProxyConfiguration.change_tor_ip_address("HellO@WorlD")
        time.sleep(5)
        pass

    def make_get_request(self, url, headers, params):

        is_successful = False
        unsuccessful_count = 0
        response = None
        while not is_successful:
            unsuccessful_count += 1
            if unsuccessful_count % 10 == 0:
                AbstractJobFetcher.change_tor_ip_address()

            if unsuccessful_count % 15 == 0:
                AbstractJobFetcher.log(
                    f"Too many failures sleeping for 40 sec, for {url}, {params}, {headers}")
                time.sleep(40)

            response = requests.request("GET", url, params=params, headers=headers, proxies=self.proxies)
            if response.status_code == 200:
                is_successful = True

        return response

    @staticmethod
    def log(statement):
        print(statement)
