from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from strawberry.fastapi import GraphQLRouter
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.database import engine
from app.core.logging import setup_logging, set_request_id
from app.models.base import BaseModel
from app.api.v1 import api_router
from app.api.graphql import schema, get_graphql_context


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    BaseModel.metadata.create_all(engine)
    yield


app = FastAPI(title=settings.app_name, debug=settings.debug, lifespan=lifespan)


@app.middleware("http")
async def add_request_id_middleware(request: Request, call_next):
    request_id = set_request_id()
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


graphql_app = GraphQLRouter(schema, context_getter=get_graphql_context)
app.include_router(graphql_app, prefix="/graphql")
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {"message": "FastAPI Starter", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "ok"}
