from enum import Enum, auto
from typing import Type

from src.base.impl.gemini.GeminiLLMBasedAnalyser import GeminiLLMBasedAnalyser
from src.base.impl.linkedin.LinkedinScrapingBasedJobFetcher import LinkedinScrapingBasedJobFetcher
from src.base.impl.naukri.NaukriApiBasedJobFetcher import NaukriApiBasedJobFetcher


class JobSources(Enum):
    LINKEDIN = auto()
    NAUKRI = auto()


class AnalyserSources(Enum):
    GEMINI = auto()


linkedin_base_url = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"
naukri_base_url = "https://www.naukri.com/jobapi/v3/search"

analyser_sources: dict[AnalyserSources: Type] = {
    AnalyserSources.GEMINI: GeminiLLMBasedAnalyser()
}

job_sources: dict[JobSources: Type] = {
    JobSources.LINKEDIN: LinkedinScrapingBasedJobFetcher(linkedin_base_url),
    JobSources.NAUKRI: NaukriApiBasedJobFetcher(naukri_base_url)
}
