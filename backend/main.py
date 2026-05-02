from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import pathlib
import os

app = FastAPI(title="Data Analytics Dashboard API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Use relative paths from the current file
BASE_DIR = pathlib.Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

def read_processed_csv(filename: str):
    file_path = DATA_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail=f"Data file {filename} not found. Run analysis script first.")
    try:
        df = pd.read_csv(file_path)
        return df.to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/api/revenue")
def get_revenue():
    return read_processed_csv("monthly_revenue.csv")

@app.get("/api/top-customers")
def get_top_customers():
    return read_processed_csv("top_customers.csv")

@app.get("/api/categories")
def get_categories():
    return read_processed_csv("category_performance.csv")

@app.get("/api/regions")
def get_regions():
    return read_processed_csv("regional_analysis.csv")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
