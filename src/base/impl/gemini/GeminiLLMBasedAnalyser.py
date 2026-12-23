import json
import os
from abc import ABC

from src.base.AbstractLLMBasedAnalyser import AbstractLLMBasedAnalyser
import random
import time
import google.generativeai as genai


class GeminiLLMBasedAnalyser(AbstractLLMBasedAnalyser, ABC):
    def generate_jd_analysis(self, j_d):
        google_api_key = os.getenv("GOOGLE_API_KEY")
        if not google_api_key:
            raise RuntimeError("Set the GOOGLE_API_KEY environment variable before using Gemini.")
        genai.configure(api_key=google_api_key)
        if random.randint(0, 10) == 5:
            time.sleep(2)
        model = genai.GenerativeModel('gemini-pro')
        analysed_json = self.generate_analysed_json(j_d, model)
        min_experience, max_experience = (analysed_json.get("min_experience", 0), analysed_json.get("max_experience", 10))
        skills = json.dumps(analysed_json.get("skills", []))
        qualifications = json.dumps(analysed_json.get("qualifications", []))
        responsibilities = json.dumps(analysed_json.get("responsibilities", []))
        about_company = json.dumps(analysed_json.get("about_company", ""))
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
        prompt = """
        Task: Convert the provided job description into a structured JSON format that categorizes the essential information about the job. Use the following keys in the JSON object:

skills: A list of essential skills required for the job, summarized in single or double words, such as "Python" or "Data Analysis". If no specific skills are mentioned in the job description, provide an empty list.
responsibilities: A list of job responsibilities. If none are provided, return an empty list.
qualifications: A list of required qualifications. If none are mentioned, return an empty list.
about_company: A brief description of the company. If not provided, return an empty string.
min_experience: The minimum years of experience required, expressed as an integer. If not specified, default to 0.
max_experience: The maximum years of experience required, expressed as an integer. If not specified, default to 10.

json output format:
{
    "skills": ["List", "Of", "Strings"],
    "responsibilities": ["List", "Of", "Strings"],
    "qualifications": ["List", "Of", "Strings"],
    "about_company": "String",
    "min_experience": 0,
    "max_experience": 10
}


Notes:

Ensure that the JSON structure is valid and accurately reflects the provided data or the specified defaults.
Treat fields like skills, responsibilities, and qualifications as lists, even if they contain only one item or none.
Always verify the JSON for correctness, regardless of the input state.
This format helps in ensuring that the data extraction task is clear and that the output is consistent, making it easier to integrate into systems that may consume this JSON data.
Each item in skills list should be less than 30 chars






        """
        return j_d + prompt
