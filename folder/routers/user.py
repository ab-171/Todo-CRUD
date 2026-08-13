from fastapi import APIRouter, FastAPI, Depends
from folder import models
from folder.schemas import CreateUser,GetUser
from sqlalchemy.orm import Session
from folder.database import SessionLocal, get_db

router = APIRouter(tags=["user"])

@router.post("/create-user",response_model=CreateUser)
async def create_new_user(user:CreateUser,db:Session = Depends(get_db)):
  print(user.model_dump())
  new_user = models.User( **user.model_dump())
  db.add(new_user)
  db.commit()
  db.refresh(new_user)
  return new_user

