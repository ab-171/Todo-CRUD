from fastapi import FastAPI

from folder.database import Base,engine
from .routers import user,tasks

from . import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user.router)
app.include_router(tasks.router)