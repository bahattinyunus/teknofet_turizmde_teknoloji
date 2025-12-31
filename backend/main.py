from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(
    title="Gezginİz API",
    description="Backend API for Gezginİz (TravelerTrace) Tourism Assistant",
    version="0.1.0"
)

class TourismSpot(BaseModel):
    id: int
    name: str
    description: str
    location: str
    category: str

# Mock Database
spots_db = [
    TourismSpot(id=1, name="Sümela Manastırı", description="Tarihi Ortodoks manastır kompleksi.", location="Trabzon, Maçka", category="Tarih"),
    TourismSpot(id=2, name="Uzungöl", description="Doğa harikası heyelan set gölü.", location="Trabzon, Çaykara", category="Doğa"),
    TourismSpot(id=3, name="Ayasofya Müzesi", description="Geç Bizans mimarisinin güzel bir örneği.", location="Trabzon, Ortahisar", category="Tarih, Müze"),
]

@app.get("/")
async def read_root():
    """Health check and welcome message."""
    return {"message": "Welcome to Gezginİz API! Your digital compass in tourism."}

@app.get("/spots", response_model=List[TourismSpot])
async def get_spots():
    """Get all tourism spots."""
    return spots_db

@app.get("/recommend/{category}")
async def recommend_spot(category: str):
    """Simple recommendation based on category."""
    recommendations = [spot for spot in spots_db if category.lower() in spot.category.lower()]
    return {"status": "success", "recommendations": recommendations}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
