from fastapi import FastAPI
from .database import Base, engine
from .routers import users, tasks

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Todo API", version="1.0.0")

app.include_router(users.router)
app.include_router(tasks.router)

@app.get("/")
def root():
    return {"mensaje": "API funcionando"}