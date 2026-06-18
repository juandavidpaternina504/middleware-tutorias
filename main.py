from fastapi import FastAPI

from app.routes.middleware_routes import (
    router as middleware_router
)

app = FastAPI(
    title="Middleware CECAR"
)

app.include_router(
    middleware_router
)


@app.get("/")
def inicio():

    return {
        "mensaje": "Middleware CECAR"
    }