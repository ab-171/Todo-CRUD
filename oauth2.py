from datetime import datetime,timedelta
from sqlalchemy import select
from folder.models import User
from fastapi import Depends, HTTPException
from jose import JWTError, jwt
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from folder import schemas
from folder.config import settings
from folder.database import get_db
from sqlalchemy.orm import Session


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expiry

def create_access_token(data:dict):
  data_copy = data.copy()
  expiry = datatime.now() + timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES)
  data_copy.update({"exp":expiry})
  encoded_jwt = jwt.encode(data_copy)
  return encoded_jwt

def verify_access_token(token:str,credentials_exceptions):
  try:
    decoded_token = jwt.decode(token,SECRET_KEY,ALGORITHM)
    uid:str = decoded_token.get("user_id")
    if uid is None: raise credentials_exceptions
    token_data = schemas.TokenData(id=uid)
  except JWTError as e:
    print(e)
    raise credentials_exceptions
  except AssertionError as e:
    print(e)
  return token_data

#explanation for this is needed
def get_current_user(token:str = Depends(oauth2_scheme),db:Session = Depends(get_db)):
  credential_exception = HTTPException(401,detail="Couldnt verify access token",headers={"WWW-Authenticate":"Bearer"})
  token = verify_access_token(token, credentials_exceptions=credential_exception)
  utg = select(User).where(User.user_id == token.id)
  user = db.execute(utg).scalar_one_or_none()
  if user is None:
    raise credential_exception
  return user
  