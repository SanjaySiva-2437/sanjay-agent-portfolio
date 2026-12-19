from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config_loader import load_config
from app.routes import health
from app.settings import Settings, get_settings


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()
    is_dev = settings.app_env == "development"

    app = FastAPI(
        title="Sanjay's AI-agent portfolio API",
        docs_url="/docs" if is_dev else None,
        redoc_url=None,
        openapi_url="/openapi.json" if is_dev else None,
    )
    app.state.config = load_config()
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
    )
    app.include_router(health.router)
    return app


app = create_app()
