from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import io
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


DATABASE_URL = "sqlite:///./database.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    email = Column(String)

Base.metadata.create_all(bind=engine)


@app.post("/upload-csv")
async def upload_csv(file: UploadFile = File(...)):
   
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files allowed")

  
    contents = await file.read()
    if len(contents) > 5 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="File too large (max 5MB)")

    try:
      
        df = pd.read_csv(io.StringIO(contents.decode("utf-8")))

       
        required_columns = {"name", "age", "email"}
        if not required_columns.issubset(df.columns):
            raise HTTPException(
                status_code=400,
                detail=f"CSV must contain columns: {required_columns}"
            )

     
        db = SessionLocal()
        inserted_rows = 0

        for _, row in df.iterrows():
            user = User(
                name=str(row["name"]),
                age=int(row["age"]),
                email=str(row["email"])
            )
            db.add(user)
            inserted_rows += 1

        db.commit()
        db.close()

        return {
            "filename": file.filename,
            "rows_processed": len(df),
            "rows_inserted": inserted_rows,
            "columns": list(df.columns)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))