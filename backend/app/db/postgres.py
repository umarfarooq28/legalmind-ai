from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from datetime import datetime

import os 

from dotenv import load_dotenv

load_dotenv()


# ─────────────────────────────────────────
# Database connection
# ─────────────────────────────────────────

POSTGRES_URL = os.getenv("POSTGRES_URL")

engine = create_engine(POSTGRES_URL)
Session_Local = sessionmaker(bind=engine, autocommit = False, autoflush=False)
Base = declarative_base()


#------------------------------------
#Create tables 
#-------------------------------------

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key= True, index= True)
    name = Column(String(100), nullable = False)
    email = Column(String(100) , nullable = False, unique = True)
    hased_password = Column(String(255), nullable = False)
    role = Column(String(255), default = "viewer")
    created_at = Column(DateTime, default = datetime.utcnow)

class UploadDocuments(Base):

    __tablename__ = "uploaded_documents"

    id = Column(Integer, primary_key = True, index = True)
    job_id = Column(String,unique= True, index= True )
    filename    = Column(String(255), nullable=False)
    file_path   = Column(String(500), nullable=False)
    file_size   = Column(Float, nullable=True)       # in KB
    status      = Column(String(50), default="processing")  # processing/done/failed
    uploaded_by = Column(String(100), nullable=True)
    uploaded_at = Column(DateTime, default=datetime.utcnow)

class QueryHistory(Base):
    __tablename__ = "query_history"

    id         = Column(Integer, primary_key=True, index=True)
    question   = Column(Text, nullable=False)
    answer     = Column(Text, nullable=False)
    sources    = Column(Text, nullable=True)    # stored as JSON string
    asked_by   = Column(String(100), nullable=True)
    rating     = Column(Integer, nullable=True) # 1-5 from feedback
    created_at = Column(DateTime, default=datetime.utcnow)


def init_db():
    Base.metadata.create_all(bind=engine)
    print("[PostgreSQL] Tables created successfully")


def get_db():
    db = Session_Local()
    try:
        yield db
    finally:
        db.close()