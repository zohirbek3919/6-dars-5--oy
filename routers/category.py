from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
import crud, schemas

router = APIRouter(prefix="/categories", tags=["Category"])

@router.post("/")
async def create(category: schemas.CategoryCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_category(db, category.name)

@router.get("/")
async def list_categories(db: AsyncSession = Depends(get_db)):
    return await crud.get_categories(db)

@router.get("/{id}")
async def one_category(id: int, db: AsyncSession = Depends(get_db)):
    return await crud.get_category(db, id)

@router.delete("/{id}")
async def remove_category(id: int, db: AsyncSession = Depends(get_db)):
    return await crud.delete_category(db, id)