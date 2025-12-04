from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import logging

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Call Center Helper Backend API",
    description="API for aggregating customer data and providing call center agent support.",
    version="0.0.1",
)

# --- Configuration from Environment Variables ---
CCH_API_PORT = int(os.getenv("CCH_API_PORT", 8000))
CCH_ENVIRONMENT = os.getenv("CCH_ENVIRONMENT", "development")

# Example Pydantic model for a request (will be expanded later)
class CustomerSearchRequest(BaseModel):
    query: str

# Example Pydantic model for a response (will be expanded later)
class CustomerDataResponse(BaseModel):
    customer_id: str
    name: str
    email: str
    phone: str
    source: str
    details: dict

# --- Health Check Endpoint ---
@app.get("/health", summary="Health Check", response_model=dict)
async def health_check():
    """
    Checks the health of the API.
    """
    return {"status": "healthy", "environment": CCH_ENVIRONMENT}

# --- Placeholder for future Customer Search Endpoint ---
@app.post("/api/v1/customer/search", summary="Search Customer Data", response_model=CustomerDataResponse)
async def search_customer(request: CustomerSearchRequest):
    """
    Searches for customer data across integrated sources (HubSpot, Snowflake).
    This is a placeholder and will be implemented with actual data fetching logic.
    """
    logger.info(f"Received customer search request: {request.json()}")

    # Simulate data fetching
    if request.query == "test@example.com":
        return CustomerDataResponse(
            customer_id="CUST001",
            name="Test User",
            email="test@example.com",
            phone="+1234567890",
            source="HubSpot",
            details={"last_interaction": "2023-10-26", "tier": "Gold"}
        )
    elif request.query == "snowflake_id_123":
        return CustomerDataResponse(
            customer_id="SNOW123",
            name="Snowflake Customer",
            email="snow@example.com",
            phone="+1987654321",
            source="Snowflake",
            details={"data_warehouse_segment": "High Value", "last_purchase": "2023-11-15"}
        )
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Customer with query '{request.query}' not found."
        )

# --- Placeholder for future Authentication and Audit Logging ---
# These will be implemented as dependencies or middleware.

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=CCH_API_PORT)
