from fastapi import FastAPI, HTTPException
from app.pipeline import run_pipeline
from app.schema import LeadRequest, LeadResponse
from typing import List

app = FastAPI()

# Define the root endpoint
@app.get("/")
def read_root():
    """Root endpoint for the API."""
    return {"message": "Welcome to the Lead Generation API"}

# Define the endpoint for lead generation
@app.post("/generate-leads", response_model=List[LeadResponse])
def generate_leads(request: LeadRequest):
    """Generate leads based on the provided request parameters.
    :param request: LeadRequest containing industry, employee range, and optional location
    :return: List of LeadResponse containing company name, website, size, insights, and outreach message
    """

    try:
        response = run_pipeline(request)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))