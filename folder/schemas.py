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
