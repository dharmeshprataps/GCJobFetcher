from enum import Enum, auto
from typing import Type

from src.base.impl.linkedin.LinkedinScrapingBasedJobFetcher import LinkedinScrapingBasedJobFetcher

proxies = {
    'http': 'socks5h://127.0.0.1:9050',
    'https': 'socks5h://127.0.0.1:9050'
}


class JobSources(Enum):
    LINKEDIN = auto()


    # def initialise_sources(self, proxies: dict):
    #     proxies = proxies


job_sources: dict[JobSources: Type] = {
    JobSources.LINKEDIN: LinkedinScrapingBasedJobFetcher(proxies)
}
