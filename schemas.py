from pydantic import BaseModel

class CategoryCreate(BaseModel):
    name: str

class CategoryOut(CategoryCreate):
    id: int

    class Config:
        from_attributes = True


class NewsCreate(BaseModel):
    title: str
    content: str
    category_id: int

class NewsOut(NewsCreate):
    id: int

    class Config:
        from_attributes = True