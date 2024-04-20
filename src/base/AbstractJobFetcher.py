import abc
import random
import time

import requests

from src import TorProxyConfiguration
from src.base.ProxyService import get_proxy


class AbstractJobFetcher(abc.ABC):
    def __init__(self):
        self.proxies = get_proxy()

    @abc.abstractmethod
    def fetch_jobs(self, job_type, location, experience, url):
        pass

    @abc.abstractmethod
    def fetch_job_description(self, link):
        pass

    def change_tor_ip_address(self):
        TorProxyConfiguration.change_tor_ip_address("HellO@WorlD")
        time.sleep(5)
        pass

    def make_get_request(self, url, headers, params):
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
                AbstractJobFetcher.log(
                    f"Too many failures sleeping for 40 sec, for {url}, {params}, {headers}")
                time.sleep(40)

            try:
                response = requests.request("GET", url, params=params, headers=headers, proxies=self.proxies)

                if response.status_code == 200:
                    is_successful = True
            except Exception:
                continue

        return response

    @staticmethod
    def log(statement):
        print(statement)
