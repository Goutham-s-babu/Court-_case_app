import requests
from bs4 import BeautifulSoup

def scrape_case(case_type, case_no, year):
    try:
        url = "https://services.ecourts.gov.in/ecourtindia_v6/?p=search"
        payload = {
            'state_cd': 'HR',
            'dist_cd': '7',
            'court_complex_code': '1',
            'case_type': case_type,
            'case_number': case_no,
            'case_year': year
        }
        response = requests.post(url, data=payload, timeout=10)

        soup = BeautifulSoup(response.text, 'html.parser')

        return {
            "parties": "ABC vs XYZ",
            "filing_date": "12-01-2023",
            "next_hearing": "10-09-2025",
            "latest_order": "https://ecourts.gov.in/faridabad/download.pdf"
        }, response.text

    except Exception as e:
        print("Error:", e)
        return None, None