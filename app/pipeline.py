from app.leadgen.pdl_client import search_company
from app.scraper.website_scraper import scrape_website
from app.llm.message_generator import generate_message
from app.schema import LeadRequest, LeadResponse
from app.utils.file_save import save_json
from typing import List

def run_pipeline(request: LeadRequest) -> List[LeadResponse]:
    """
    Run the lead generation pipeline.
    :param request: LeadRequest containing industry, employee range, and optional location
    :return: List of LeadResponse containing company name, website, size, insights, and outreach message
    """
    # Step 1: Search for companies using PDL API
    companies = search_company(request.industry, request.employee_range, request.location)

    outreach_message = []
    
    for company in companies:
        company_name = company.get("name", "")
        website = company.get("website", "")
        size = company.get("size", "")

        # Step 2: Scrape the company's website for insights
        insights = scrape_website(website)

        # If no insights are found, use a default message or summary from the company data
        if not insights:
            insights = [company.get("summary", "No insights available.")]

        # Step 3: Generate an outreach message using the LLM
        message = generate_message(company_name, insights)

        enriched = LeadResponse(
            company_name=company_name,
            website=website,
            size=size,
            insights=insights,
            outreach_message=message
        )

        outreach_message.append(enriched)

    # Save the outreach messages to a JSON file
    save_json([lead.dict() for lead in outreach_message])

    return outreach_message