from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Dict

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# 2026 Database: [Base Cost/sqft, Cement/bag, Steel/kg, Sand/ton, Bricks/unit]
CITY_DB = {
    "hyderabad": [2200, 390, 72, 65, 9], "mumbai": [3500, 440, 78, 95, 12],
    "delhi": [2900, 410, 75, 80, 10], "bangalore": [2500, 420, 74, 85, 11],
    "chennai": [2100, 380, 70, 60, 8], "pune": [2300, 400, 73, 75, 9],
    "kolkata": [2000, 370, 68, 55, 7], "vizag": [1900, 365, 67, 50, 7],
    "jaipur": [1850, 375, 68, 60, 8], "lucknow": [1800, 370, 67, 55, 7],
    "dubai": [320, 25, 3, 10, 3], "new york": [550, 12, 1.5, 5, 2]
}

class Project(BaseModel):
    city: str
    area: float = Field(..., gt=0)
    floors: int = Field(..., gt=0)
    project_type: str

@app.post("/login")
async def login(data: Dict[str, str]):
    if data.get("username") == "admin" and data.get("password") == "1234":
        return {"status": "success"}
    raise HTTPException(status_code=401, detail="Invalid Credentials")

@app.post("/generate-plan")
async def generate(data: Project):
    city_key = data.city.lower().strip()
    if city_key not in CITY_DB:
        raise HTTPException(status_code=404, detail="City not found")
    
    val = CITY_DB[city_key]
    
    # 2026 Thumb Rules for Material Estimation
    total_built_up_area = data.area * data.floors
    q_cement = round(total_built_up_area * 0.45) # bags
    q_steel = round(total_built_up_area * 4.0)   # kg
    q_sand = round(total_built_up_area * 1.6)    # tons
    q_bricks = round(total_built_up_area * 9.5)  # pcs
    
    # Cost Multipliers
    floor_mult = 1 + (0.18 * (data.floors - 1))
    type_mult = 1.35 if data.project_type.lower() == "commercial" else 1.0
    
    total_cost = data.area * val[0] * floor_mult * type_mult
    currency = "₹" if val[0] > 1000 else "$"
    
    return {
        "cost": f"{currency}{round(total_cost, 2):,}",
        "time": round(8 + (data.area / 700) + (data.floors * 2.5), 1),
        "materials": {
            "cement": {"qty": q_cement, "rate": val[1], "total": round(q_cement * val[1])},
            "steel": {"qty": q_steel, "rate": val[2], "total": round(q_steel * val[2])},
            "sand": {"qty": q_sand, "rate": val[3], "total": round(q_sand * val[3])},
            "bricks": {"qty": q_bricks, "rate": val[4], "total": round(q_bricks * val[4])}
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)