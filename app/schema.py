from pydantic import BaseModel, Field
from typing import Optional, List

# Define the schema for the lead generation request and response
class LeadRequest(BaseModel):
    industry: str = Field(..., example="computer software")
    employee_range: str = Field(..., example="10-200")
    location: Optional[str] = Field(default=None, example="New delhi")


# Define the schema for the lead generation response
class LeadResponse(BaseModel):
    company_name: str
    website: str
    size: str
    insights: List[str]
    outreach_message: str

