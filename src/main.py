from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
import logging
import time

from src.core.config import settings
from src.api.router import api_router

# Initialize Structured Logger
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] [%(name)s] %(message)s"
)
logger = logging.getLogger("orchestrator")

def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        description="High-Performance Distributed Multi-Agent Cognitive Mesh Gateway",
        version="1.0.0",
        openapi_url=f"{settings.API_V1_STR}/openapi.json"
    )

    # Set all CORS enabled origins
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Inclusion of modular API sub-routers
    app.include_router(api_router, prefix=settings.API_V1_STR)

    @app.middleware("http")
    async def add_process_time_header(request, call_next):
        start_time = time.time()
        response = await call_next(request)
        process_time = time.time() - start_time
        response.headers["X-Process-Time"] = str(process_time)
        logger.info(f"Request {request.url.path} processed in {process_time:.4f}s")
        return response

    @app.get("/health", tags=["System"])
    def health_check():
        return {"status": "healthy", "timestamp": time.time()}

    return app

app = create_app()
