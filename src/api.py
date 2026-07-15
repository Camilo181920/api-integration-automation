from fastapi import FastAPI, HTTPException

from src.api_client import fetch_users
from src.storage import load_customers, save_customers
from src.transformer import transform_users
from src.utils import setup_logger

logger = setup_logger()

app = FastAPI(
    title="API Integration Automation",
    description=("REST API service for external data synchronization."),
    version="1.0.0",
)


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "api-integration-automation",
    }


@app.post("/sync")
def sync_users():

    logger.info("Starting synchronization")

    try:

        users = fetch_users()

        transformed_users = transform_users(users)

        save_customers(transformed_users)

        return {
            "message": "Synchronization completed",
            "records": len(transformed_users),
        }

    except Exception as exc:

        logger.exception("Synchronization failed")

        raise HTTPException(
            status_code=500,
            detail=str(exc),
        ) from exc


@app.get("/customers")
def get_customers():

    customers = load_customers()

    return {
        "count": len(customers),
        "data": customers,
    }
