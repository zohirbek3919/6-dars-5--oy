from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import engine, Base
from routers import category, news


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(category.router)
app.include_router(news.router)