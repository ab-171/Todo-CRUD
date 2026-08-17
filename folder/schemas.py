from typing import Optional

from pydantic import BaseModel, EmailStr

class CreateUser(BaseModel):
  email:EmailStr
  name:str
  password:str

class GetUser(BaseModel):
  name:str

class Task(BaseModel):
  task_name:str
  priority_level:int

class TokenData(BaseModel):
  id:Optional[str] = None

class Token(BaseModel):
  access_token:str
  token_type:str

class TaskUpdate(BaseModel):
  task_name:str
  is_completed:bool

class CreatedNewTask(BaseModel):
  task_name:str
  is_completed:bool
  priority_level:int