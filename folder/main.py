from fastapi import FastAPI
from folder.database import Base,engine
from .routers import user,tasks,auth

from . import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user.router)
app.include_router(tasks.router)
app.include_router(auth.router)

@app.get("/")
def welcome():
	return {"Hello":"Welcome to my todo app!"}