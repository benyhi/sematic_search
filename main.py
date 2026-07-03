from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI
from httpx import request
from pydantic import BaseModel
from sqlalchemy import select, func, case
from sqlalchemy.orm import Session

from db.db import get_db, init_db
from db.models import Product

from embedding_service import Embeder

EmbederInstance = Embeder()

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(lifespan=lifespan)

DBSession = Annotated[Session, Depends(get_db)]


class SearchRequest(BaseModel):
    text: str
    limit: int = 5

@app.post("/products/search")
def search_products(request: SearchRequest, db: DBSession):
    query = request.text.strip().lower()

    query_embedding = EmbederInstance.embed(query)

    distance = Product.embedding.cosine_distance(query_embedding)
    semantic_score = 1 - distance

    name_match = func.lower(Product.name).like(f"%{query}%")
    description_match = func.lower(Product.description).like(f"%{query}%")
    category_match = func.lower(Product.category).like(f"%{query}%")

    lexical_boost = (
        case((name_match, 0.50), else_=0.0)
        + case((description_match, 0.15), else_=0.0)
        + case((category_match, 0.15), else_=0.0)
    )

    final_score = semantic_score + lexical_boost

    stmt = (
        select(
            Product,
            distance.label("distance"),
            semantic_score.label("semantic_score"),
            lexical_boost.label("lexical_boost"),
            final_score.label("final_score"),
        )
        .order_by(final_score.desc())
        .limit(request.limit)
    )

    results = db.execute(stmt).all()

    return [
        {
            "id": product.id,
            "name": product.name,
            "category": product.category,
            "description": product.description,
            "stock": product.stock,
            "price": product.price,
            "distance": float(distance),
            "semantic_score": float(semantic_score),
            "lexical_boost": float(lexical_boost),
            "final_score": float(final_score),
        }
        for product, distance, semantic_score, lexical_boost, final_score in results
    ]