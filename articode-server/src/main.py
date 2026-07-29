import time
import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager

from src.config import settings
from src.api.lint import router as lint_router
from src.api.fix import router as fix_router
from src.api.template import router as template_router
from src.api.changelog import router as changelog_router
from src.api.code_reflect import router as code_reflect_router
from src.api.edge_cases import router as edge_cases_router
from src.api.feedback import router as feedback_router
from src.api.dashboard import router as dashboard_router
from src.routers.vector_store import router as vector_store_router
start_time = time.time()


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(
    title="Articode Sidecar",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(lint_router)
app.include_router(fix_router)
app.include_router(template_router)
app.include_router(changelog_router)
app.include_router(code_reflect_router)
app.include_router(edge_cases_router)
app.include_router(feedback_router)
app.include_router(dashboard_router)
app.include_router(vector_store_router)


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "model": settings.model,
        "uptime": round(time.time() - start_time, 2),
    }


def main():
    uvicorn.run(
        "src.main:app",
        host=settings.host,
        port=settings.port,
        log_level=settings.log_level,
    )


if __name__ == "__main__":
    main()
