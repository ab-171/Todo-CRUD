from fastapi import APIRouter,Depends, HTTPException
from sqlalchemy import insert, update
from folder.schemas import Task
from folder.database import get_db
from sqlalchemy.orm import Session
from folder.models import Tasks

router = APIRouter()

@router.post("/add-task/{id}")
async def add_new_task(task:Task,id:str,db:Session = Depends(get_db)):
  try:
    nttbi = insert(Tasks).values(
    task_name=task.task_name,
    priority_level=task.priority_level,
    user_id=id
    )
    db.execute(nttbi)
    db.commit()
    return {"Success" : "Added task successsfully"}
  except Exception as e:
    db.rollback()
    raise HTTPException(500,detail=str(e))