from datetime import datetime
from fastapi import APIRouter, HTTPException
from agents.validation_agent import run_validation_agent
from agents.product_agent import run_product_agent
from agents.brand_agent import run_brand_agent
from agents.marketing_agent import run_marketing_agent
from models.schemas import BlueprintRequest
from services.db import blueprints_collection

router = APIRouter()


@router.post("/generate-blueprint")
async def generate_blueprint(payload: BlueprintRequest):
    validation = await run_validation_agent(**payload.model_dump())
    product = await run_product_agent(**payload.model_dump())
    branding = await run_brand_agent(**payload.model_dump())
    marketing = await run_marketing_agent(**payload.model_dump())
    return {
        "validation": validation,
        "product": product,
        "branding": branding,
        "marketing": marketing,
    }


@router.post("/save-blueprint")
async def save_blueprint(payload: dict):
    payload["created_at"] = datetime.utcnow()
    result = blueprints_collection.insert_one(payload)
    return {"id": str(result.inserted_id), "message": "Blueprint saved"}


@router.get("/blueprints")
async def get_blueprints():
    docs = list(blueprints_collection.find().sort("created_at", -1).limit(50))
    for doc in docs:
        doc["id"] = str(doc.pop("_id"))
    return docs
