from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import engine, get_db
from models import Base
from schemas import ContactCreate, ContactResponse
import crud

app = FastAPI()


@app.on_event("startup")
async def startup():
    # Create tables if they don't exist
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.post("/contacts", response_model=ContactResponse)
async def create_contact(contact: ContactCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_contact(db, contact)


@app.get("/contacts", response_model=list[ContactResponse])
async def list_contacts(db: AsyncSession = Depends(get_db)):
    return await crud.get_contacts(db)