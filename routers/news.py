from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
import crud, schemas

router = APIRouter(prefix="/news", tags=["News"])

@router.post("/")
async def create(news: schemas.NewsCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_news(db, news)

@router.get("/")
async def list_news(db: AsyncSession = Depends(get_db)):
    return await crud.get_news(db)

@router.get("/{id}")
async def one_news(id: int, db: AsyncSession = Depends(get_db)):
    return await crud.get_one_news(db, id)

@router.delete("/{id}")
async def remove_news(id: int, db: AsyncSession = Depends(get_db)):
    return await crud.delete_news(db, id)