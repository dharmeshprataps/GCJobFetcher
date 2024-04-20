import abc
from abc import ABC

from src.base.AbstractJDAnalyser import AbstractJDAnalyser


class AbstractLLMBasedAnalyser(AbstractJDAnalyser, ABC):

    @abc.abstractmethod
    def generate_jd_analysis(self, j_d):
        pass

    @abc.abstractmethod
    def generate_gpt_prompt(self, j_d):
        pass
