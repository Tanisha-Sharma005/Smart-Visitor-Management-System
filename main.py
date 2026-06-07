import uvicorn
from fastapi import FastAPI
import database
import models
from routes import auth, visitor

# Create MySQL tables smoothly if they don't exist yet on target host profile execution
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title="Smart Corporate Visitor Identification Engine",
    description="FastAPI + MySQL Standard Enterprise Core Micro-routing Architecture documentation UI engine dashboard panel context setup blueprint",
    version="3.0.0"
)

app.include_router(auth.router)
app.include_router(visitor.router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)