import abc


class AbstractJDAnalyser(abc.ABC):

    @abc.abstractmethod
    def generate_jd_analysis(self, j_d):
        pass
