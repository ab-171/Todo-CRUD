from fastapi import APIRouter, Depends, HTTPException, utils
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from folder import models, schemas
from sqlalchemy.orm import Session
from folder.database import get_db
from folder import utils
import oauth2

router = APIRouter(tags=["Authentication"])

@router.post("/login",response_model=schemas.Token)
def login(user_details:OAuth2PasswordRequestForm=Depends(),db:Session = Depends(get_db)):
  utba = select(models.User).where(models.User.name == user_details.username)
  user_found_or_not = db.execute(utba).scalar_one_or_none()
  if not user_found_or_not: raise HTTPException(403,details="No user with given credentials found!")
  if not utils.verify_pass(user_details.password,user_found_or_not.password):
    raise HTTPException(403, "Invalid Password")
  access_token = oauth2.create_access_token(data={"user_id":str(user_found_or_not.user_id)})
  
  return{"access_token":access_token, "token_type":"bearer"}
