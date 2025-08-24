from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import os
from src.models.database import Database
from src.handlers.financial_items import FinancialItemsHandler
import logging
from typing import List

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Financial Tracker API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database and handler
db = Database()
financial_handler = FinancialItemsHandler(db)

# Pydantic models
class FinancialItemCreate(BaseModel):
    name: str = Field(..., description="Name of the financial item")
    price: float = Field(..., description="Price of the financial item", gt=0)

class FinancialItem(BaseModel):
    id: int
    name: str
    price: float
    created_at: str

class HealthResponse(BaseModel):
    status: str

@app.get("/items", response_model=List[FinancialItem])
async def get_items():
    """Retrieve all financial tracker items."""
    try:
        items = financial_handler.get_all_items()
        return items
    except Exception as e:
        logger.error(f"Error retrieving items: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.post("/items", response_model=FinancialItem, status_code=201)
async def create_item(item: FinancialItemCreate):
    """Add a new financial item to the tracker."""
    try:
        created_item = financial_handler.create_item(item.name, item.price)
        return created_item
    except Exception as e:
        logger.error(f"Error creating item: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}

if __name__ == '__main__':
    import uvicorn
    port = int(os.environ.get('PORT', 3000))
    uvicorn.run(app, host='0.0.0.0', port=port)
