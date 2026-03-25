from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from models import Category, News

# CATEGORY CRUD

async def create_category(db: AsyncSession, name: str):
    obj = Category(name=name)
    db.add(obj)
    await db.commit()
    await db.refresh(obj)
    return obj

async def get_categories(db: AsyncSession):
    result = await db.execute(select(Category))
    return result.scalars().all()

async def get_category(db: AsyncSession, category_id: int):
    result = await db.execute(select(Category).where(Category.id == category_id))
    return result.scalar_one_or_none()

async def delete_category(db: AsyncSession, category_id: int):
    obj = await get_category(db, category_id)
    if obj:
        await db.delete(obj)
        await db.commit()
    return obj


# NEWS CRUD

async def create_news(db: AsyncSession, data):
    obj = News(**data.dict())
    db.add(obj)
    await db.commit()
    await db.refresh(obj)
    return obj

async def get_news(db: AsyncSession):
    result = await db.execute(select(News))
    return result.scalars().all()

async def get_one_news(db: AsyncSession, news_id: int):
    result = await db.execute(select(News).where(News.id == news_id))
    return result.scalar_one_or_none()

async def delete_news(db: AsyncSession, news_id: int):
    obj = await get_one_news(db, news_id)
    if obj:
        await db.delete(obj)
        await db.commit()
    return obj