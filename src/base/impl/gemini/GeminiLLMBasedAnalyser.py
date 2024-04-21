import json
from abc import ABC

from src.base.AbstractLLMBasedAnalyser import AbstractLLMBasedAnalyser
import random
import time
import google.generativeai as genai


class GeminiLLMBasedAnalyser(AbstractLLMBasedAnalyser, ABC):
    def generate_jd_analysis(self, j_d):
        print(time.time().__str__() + " -> ")
        GOOGLE_API_KEY = "REDACTED_GOOGLE_API_KEY"
        genai.configure(api_key=GOOGLE_API_KEY)
        if random.randint(0, 10) == 5:
            time.sleep(2)
        model = genai.GenerativeModel('gemini-pro')
        analysed_json = self.generate_analysed_json(j_d, model)
        min_experience, max_experience = (analysed_json["min_experience"], analysed_json["max_experience"])
        skills = json.dumps(analysed_json["skills"])
        qualifications = json.dumps(analysed_json["qualifications"])
        responsibilities = json.dumps(analysed_json["responsibilities"])
        about_company = json.dumps(analysed_json["about_company"])
        print(time.time().__str__() + " -> ")
        return {
            "about_company": about_company,
            "responsibilities": responsibilities,
            "skills": skills,
            "min_experience": min_experience,
            "qualifications": qualifications,
            "max_experience": max_experience
        }

    def generate_analysed_json(self, j_d, model):
        is_successful = False
        analysed_json = None
        while not is_successful:
            try:
                response = model.generate_content(self.generate_gpt_prompt(j_d))
                analysed_json = json.loads(response.text[response.text.find("{"): response.text.find("}") + 1])
                is_successful = True
            except Exception:
                pass
        return analysed_json

    def generate_gpt_prompt(self, j_d):
        return j_d + """
            Convert this entry level job description to JSON with responsibilities, minimum experience required, max experience required, a list of 1-2 word skill required for the job, about comapny and qualifications required and give the output like:
            {
                "skills": list Of String if not found empty string,
                "responsibilities": list Of String if not found [],
                "qualifications": list Of String if not found [],
                "about_company": String if not found empty string,
                "min_experience": Integer if not found 0,
                "max_experience": Integer if not found 10
            }
            and if data not present mark it as null and max_experience and min_experience should always be an Integer not null and all these fields should always be there
            Always make sure JSON is correct no matter what
            """
