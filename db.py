from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel, Field, Session, create_engine, Relationship, select
from typing import List, Optional
import os
from dotenv import load_dotenv

load_dotenv()


DATABASE_URL = (
f"postgresql://neondb_owner:{os.getenv('NEON_PASSWORD')}@ep-royal-sunset-aiv7pnow-pooler.c-4.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
)

engine = create_engine(DATABASE_URL, echo=True)

class Post(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    content: str
    author_id: int = Field(foreign_key="user.id")

    author: "User" = Relationship(back_populates="posts")

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str
    
    posts: List[Post] = Relationship(back_populates="author")

SQLModel.metadata.create_all(engine)