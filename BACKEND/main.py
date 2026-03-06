from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# 2026 Database: [Base Cost, Cement, Steel, Sand, Bricks]
CITY_DB = {
    "hyderabad": [2200, 390, 72, 65, 9], "mumbai": [3500, 440, 78, 95, 12],
    "delhi": [2900, 410, 75, 80, 10], "bangalore": [2500, 420, 74, 85, 11],
    "chennai": [2100, 380, 70, 60, 8], "pune": [2300, 400, 73, 75, 9],
    "kolkata": [2000, 370, 68, 55, 7], "vizag": [1900, 365, 67, 50, 7],
    "jaipur": [1850, 375, 68, 60, 8], "lucknow": [1800, 370, 67, 55, 7],
    "chandigarh": [2600, 415, 74, 85, 10], "ahmedabad": [1950, 385, 69, 65, 8],
    "kochi": [2400, 425, 76, 90, 11], "indore": [1800, 370, 67, 58, 7],
    "nagpur": [1850, 375, 69, 62, 8], "patna": [1700, 360, 65, 45, 6],
    "surat": [2000, 390, 70, 70, 9], "bhopal": [1750, 365, 66, 55, 7],
    "kanpur": [1800, 370, 67, 55, 7], "new york": [550, 12, 1.5, 5, 2],
    "london": [480, 10, 1.2, 4, 1.5], "dubai": [320, 25, 3, 10, 3]
}

class Project(BaseModel):
    city: str
    area: float
    floors: int
    project_type: str

@app.post("/login")
def login(data: dict):
    if data.get("username") == "admin" and data.get("password") == "test pass":
        return {"status": "success"}
    raise HTTPException(status_code=401, detail="Invalid Credentials")

@app.post("/generate-plan")
def generate(data: Project):
    city_key = data.city.lower().strip()
    if city_key not in CITY_DB:
        raise HTTPException(status_code=404, detail="City not found")
    
    val = CITY_DB[city_key]
    # Logic: +18% structural cost per extra floor
    floor_mult = 1 + (0.18 * (data.floors - 1))
    # Logic: Commercial is 35% more expensive
    type_mult = 1.35 if data.project_type == "commercial" else 1.0
    
    total_cost = data.area * val[0] * floor_mult * type_mult
    
    return {
        "cost": f"₹{round(total_cost, 2):,}" if val[0] > 1000 else f"${round(total_cost, 2):,}",
        "time": round(9 + (data.area / 600) + (data.floors * 2), 1),
        "materials": {"cement": val[1], "steel": val[2], "sand": val[3], "bricks": val[4]}
    }