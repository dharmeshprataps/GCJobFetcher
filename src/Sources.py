from enum import Enum, auto
from typing import Type

from src.base.AbstractJDAnalyser import AbstractJDAnalyser
from src.base.AbstractJobFetcher import AbstractJobFetcher
from src.base.impl.gemini.GeminiLLMBasedAnalyser import GeminiLLMBasedAnalyser
from src.base.impl.linkedin.LinkedinScrapingBasedJobFetcher import LinkedinScrapingBasedJobFetcher


class JobSources(Enum):
    LINKEDIN = auto()


class AnalyserSources(Enum):
    GEMINI = auto()


analyser_sources: dict[AnalyserSources: Type] = {
    AnalyserSources.GEMINI: GeminiLLMBasedAnalyser()
}

job_sources: dict[JobSources: Type] = {
    JobSources.LINKEDIN: LinkedinScrapingBasedJobFetcher()
}
