import requests
import os
from typing import List
from dotenv import load_dotenv
import json
load_dotenv()

PDL_SEARCH_URL = os.getenv("PDL_SEARCH_URL", "https://api.peopledatalabs.com/v5/company/search")
PDL_API_KEY = os.getenv("PDL_API_KEY")

HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json",
    "X-API-Key": PDL_API_KEY
}


def search_company(industry:str, employee_range:str, location:str | None) -> List[dict]:
    """
    Search for companies based on industry, employee range, and location.
    
    :param industry: Industry of the company
    :param employee_range: Employee range of the company
    :param location: Location of the company
    :return: JSON response from the People Data Labs API
    
    """

    min_employees, max_employees = employee_range.split('-')

    query ={
        "bool": {
            "must": [
            {
                "term": {
                    "industry": industry
                }
            },
            {
                "bool": {
                "should": [
                    {
                    "term": {
                        "employee_count": min_employees
                    }
                    },
                    {
                    "term": {
                        "employee_count": max_employees
                    }
                    }
                ]
                }
            },
            ]
        }
    }

    if location:
        query["bool"]["must"].append({
            "term": {
                "location.locality": location
            }
        })

    payload = {
        "query": json.dumps(query),
        "size": 1,
    }

    try:
        response = requests.post(PDL_SEARCH_URL, headers=HEADERS, json=payload)  # Ensure to use json=payload for automatic JSON serialization
        response.raise_for_status()  # Raise an error for bad responses
        data = response.json()
        data =  data.get("data", [])

        leads = []
        for company in data:
            lead = {
                "name": company.get("name"),
                "size": company.get("size"),
                "employee_count": company.get("employee_count"),
                "website": company.get("website"),
                "summary": company.get("summary"),
                "tags": company.get("tags", []),
            }
            leads.append(lead)

        print(f'[PDL] Found {len(leads)} companies matching the criteria.')
        return leads
    
    except requests.exceptions.RequestException as e:
        print(f"[PDL ERROR] An error occurred while searching for companies: {e}")
        return []
    


if __name__ == "__main__":
    # Example usage
    industry = "computer software"
    employee_range = "10-200"
    location = "San Francisco"
    
    companies = search_company(industry, employee_range, location)
    for company in companies:
        print(company)