import json

import requests


def push_jobs_to_server(analysed_json):
    api_endpoint = 'http://ec2-3-108-162-37.ap-south-1.compute.amazonaws.com/job-dump'
    headers = {
        'X-AUTH-TOKEN': 'yCqBEYm6fQlKpOUjPgMUHU7ebmVYcoQp',
        'Content-Type': 'application/json'
    }
    response = None
    try:
        max_exp = int(analysed_json["max_exp"])
    except Exception:
        max_exp = 10

    try:
        min_exp = int(analysed_json["min_exp"])
    except Exception:
        min_exp = 0
    try:
        analysed_json['skills'] = json.loads(analysed_json["skills"]) if (check_if_float(analysed_json['skills'])) != "" else []
        job_location_id_map = {'ffb61004-fe4f-433d-bc88-d790d97cc1ad': 'Bengaluru, Karnataka, India',
                               '8ff7c729-cf88-45fc-8f64-c8088d267ed1': 'Hyderabad, Telangana, India',
                               '9f9bd9d3-7cd5-40a4-bcd3-58ff669a454a': 'Pune, Maharashtra, India',
                               'e438c34b-cc65-461b-af5e-286c8ec98541': 'Chennai, Tamil Nadu, India',
                               '2f6537c4-4a36-49f3-a125-568596c748b9': 'Mumbai, Maharashtra, India',
                               '0985722d-c864-45cd-8a28-bb37b1ccccba': 'Gurgaon, Haryana, India',
                               '29b7f581-0ea8-43e8-80c7-33d872accb15': 'Noida, Uttar Pradesh, India',
                               '0ffe1180-6dc2-48a3-8be3-5966437ac6b5': 'Delhi, Delhi, India',
                               'e1f22641-e971-4796-a592-3742e2f9bc4c': 'Kolkata, West Bengal, India',
                               'cd68f849-22b0-4e0e-9563-b4786aab7355': 'Ahmedabad, Gujarat, India',
                               'ffe34525-b8ae-49b2-bbac-11a4f53ac23e': 'Coimbatore, Tamil Nadu, India',
                               'd999cf13-4c2c-4408-95eb-df998bfdd6fe': 'Jaipur, Rajasthan, India',
                               'a4bd3cfc-3845-4595-b974-8013afc828bc': 'Chandigarh, Chandigarh, India',
                               '88839422-59b2-46a9-9a29-ee4025af8408': 'Indore, Madhya Pradesh, India',
                               '256a766a-9eb7-402e-a8cc-45ee76765316': 'Kochi, Kerala, India',
                               'b9a9d6be-3a87-448f-9907-802a3ce51992': 'Thiruvananthapuram, Kerala, India',
                               '640a0705-0d42-40b3-9aff-efae10d0ad93': 'Bhubaneswar, Odisha, India',
                               '02904178-9750-4625-8099-fb23902764ce': 'Visakhapatnam, Andhra Pradesh, India',
                               'b6107054-353e-469a-8b7b-e49ed58c3084': 'Nagpur, Maharashtra, India',
                               '25327d59-0f6d-4864-b48b-948b2ff5bedc': 'Mysuru, Karnataka, India'}
        experience_level = {'1': 'Internship', '2': 'Entry Level', '3': 'Associate', '4': 'Mid Senior'}
        data = {
            "location_id": analysed_json["location"],
            "platform_job_id": str(analysed_json['job_id']),
            "title": analysed_json["title"],
            "company": analysed_json["company"],
            "min_exp": min_exp,
            "max_exp": max_exp,
            "job_location": job_location_id_map[analysed_json["location"]],
            "skills": analysed_json['skills'],
            "job_type": analysed_json['job_type'],
            "exp_type": experience_level[str(analysed_json['experience_level'])],
            "emp_type": "FULL_TIME" if analysed_json['experience_level'] != 1 else "Internship",
            "job_platform": "LINKEDIN",
            "industry": "TECH",
            "job_link": analysed_json["link"],
            "description": "",
            "company_logo": analysed_json["company_logo"],
            "qualifications": analysed_json['qualifications'],
            "about_company": check_if_float(analysed_json['about_company']),
            "responsibilities": analysed_json["responsibilities"]
        }
        if 'set()' in data["skills"]:
            data["skills"] = []

        response = requests.post(api_endpoint, headers=headers, json=data)

    except Exception:
        pass
    print(response.json())


def check_if_float(data):
    return data if type(data) != float else ""
