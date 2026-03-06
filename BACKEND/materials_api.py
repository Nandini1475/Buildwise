import random

def get_material_prices(location="Hyderabad"):
    
    base_prices = {
        "cement": 420.50,     # per bag ₹
        "steel": 62.75,       # per kg ₹
        "bricks": 8.50,       # per brick ₹
        "sand": 55.40,        # per cubic ft ₹
        "aggregate": 48.30,   # per cubic ft ₹
    }

    # simulate small market fluctuations
    prices = {}

    for material, price in base_prices.items():
        fluctuation = random.uniform(-5, 5)
        prices[material] = round(price + fluctuation, 2)

    return prices