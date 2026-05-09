from fastapi import APIRouter
from ai.predictor import predict_demand
from ai.recommender import trending_item

router = APIRouter()

@router.get("/analytics")
def analytics():
    return {
        "prediction": predict_demand(),
        "trending": trending_item()
    }
