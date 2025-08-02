import os

from dotenv import load_dotenv
from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

from app.routers.route import task_router

load_dotenv(override=True)

app = FastAPI(
    title=os.environ.get("APP_NAME"),
    version=os.environ.get("APP_VERSION"),
    docs_url=os.environ.get("DOC_URL"),
    redoc_url=os.environ.get("REDOC_URL"),
)

app.include_router(task_router)


@app.get("/scalar", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )
