import math
import pandas as pd
from fastapi import FastAPI

app = FastAPI()

def load_json(filename):
    df = pd.read_json(filename)
    records = df.to_dict(orient="records")

    for row in records:
        for k, v in row.items():
            if isinstance(v, float) and math.isnan(v):
                row[k] = None

    return records

citizens = load_json("citizens.json")
properties = load_json("properties.json")
wards = load_json("wards.json")
zones = load_json("zones.json")

@app.get("/")
def root():
    return {
        "message": "JSON Dataset API is running",
        "available_endpoints": [
            "/citizens",
            "/properties",
            "/wards",
            "/zones"
        ]
    }


@app.get("/citizens")
def get_citizens():
    return citizens

@app.get("/properties")
def get_properties():
    return properties

@app.get("/wards")
def get_wards():
    return wards

@app.get("/zones")
def get_zones():
    return zones