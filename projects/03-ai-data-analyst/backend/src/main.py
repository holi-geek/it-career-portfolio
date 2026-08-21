from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import io

# 1. Initialize FastAPI app first
app = FastAPI(title="AI Data Analyst API", version="1.0.0")

# 2. Configure CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global in-memory store for the active dataframe
active_dataset = {"df": None}

class QueryRequest(BaseModel):
    question: str

@app.get("/")
def read_root():
    return {"status": "success", "message": "AI Data Analyst Backend is online."}

@app.post("/api/upload-csv")
async def upload_csv(file: UploadFile = File(...)):
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Invalid file format. Only CSV files are accepted.")
    
    try:
        contents = await file.read()
        df = pd.read_csv(io.BytesIO(contents))
        active_dataset["df"] = df  # Store in memory
        
        profile = {
            "filename": file.filename,
            "rows": len(df),
            "columns": list(df.columns),
            "missing_values": df.isnull().sum().to_dict(),
        }
        return {"status": "success", "profile": profile}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing CSV: {str(e)}")

@app.post("/api/query-data")
async def query_data(req: QueryRequest):
    df = active_dataset.get("df")
    if df is None:
        raise HTTPException(status_code=400, detail="No active dataset loaded. Please upload a CSV first.")
    
    question = req.question.lower()
    
    try:
        answer = ""
        if "total revenue" in question or "total sales" in question:
            if "Sales" in df.columns:
                total = df["Sales"].sum()
                answer = f"The total revenue/sales across the dataset is ${total:,.2f}."
            else:
                answer = "No 'Sales' column found in this dataset."
        elif "top product" in question or "best selling" in question:
            if "Product_Name" in df.columns and "Sales" in df.columns:
                top = df.groupby("Product_Name")["Sales"].sum().idxmax()
                val = df.groupby("Product_Name")["Sales"].sum().max()
                answer = f"The top performing product is {top} with ${val:,.2f} in sales."
            else:
                answer = "Required columns ('Product_Name', 'Sales') not found."
        elif "rows" in question or "how many" in question:
            answer = f"The dataset contains {len(df):,} total rows and {len(df.columns)} columns."
        else:
            answer = f"Dataset summary: {len(df)} rows, columns include: {', '.join(df.columns)}."
            
        return {"status": "success", "answer": answer, "question": req.question}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Query execution error: {str(e)}")