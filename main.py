from fastapi import FastAPI
from contextlib import asynccontextmanager

from routes.oders import oderRouter
from routes.stats import statsRouter
from database import create_db_and_tables

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Perform any startup tasks here
    create_db_and_tables()
    print("Database and tables created successfully.")
    yield
    # Perform any shutdown tasks here
    print("Application is shutting down and Services are being stopped.")

app = FastAPI(
    lifespan=lifespan,

    title="Dabbawala API",
    description="An API for managing Dabbawala operations.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Include routers for different endpoints
app.include_router(oderRouter)
app.include_router(statsRouter)


@app.get("/healthz")
def health_check():
    return {
        "project": "Dabbawala",
        "status": "healthy",
        "message": "The application is running smoothly."
    }