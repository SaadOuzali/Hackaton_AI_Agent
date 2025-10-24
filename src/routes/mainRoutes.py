from fastapi import FastAPI, APIRouter, Depends
from helpers.datavalidation import ReqBody

main_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"],
)

@main_router.get("/")
async def welcome(req_body:ReqBody):
    
    

    return {
            "app_name":app_name,
            "app_version":app_version
    }