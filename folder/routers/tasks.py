from fastapi import APIRouter,Depends, HTTPException
from sqlalchemy import insert, update,select,delete
from folder.schemas import Task,TaskUpdate,CreatedNewTask
from folder.database import get_db
from sqlalchemy.orm import Session
from folder.models import Tasks, User
from oauth2 import get_current_user

router = APIRouter()

@router.get("/get-tasks")
def get_tasks(current_user:User = Depends(get_current_user),db:Session = Depends(get_db)):
  try:
    utts = select(Tasks).where(Tasks.user_id == current_user.user_id)
    user_tasks = db.execute(utts).scalars().all()
    if user_tasks is None: return{"Tasks": "No tasks for the given user found"}
    return user_tasks
  except Exception as e:
    raise HTTPException(200,detail = str(e))

@router.patch("/tasks/{task_id_given}")
async def update_task(updated_task:TaskUpdate, task_id_given:int, current_user:User = Depends(get_current_user),db:Session = Depends(get_db)):
  try:
    utbs = select(Tasks).where(Tasks.user_id == current_user.user_id)
    user_tasks = db.execute(utbs).scalars().all()
    if user_tasks == [] : return {"Given user has no tasks"}
    task_altered = 0
    for t in user_tasks:
      if t.user_id == task_id_given:
       for key, value in updated_task.model_dump(exclude_unset=True).items():
        setattr(t, key, value)
        task_altered = 1
    if task_altered: return{"task successfully updated!"}
    else: return{"Failed! gicen task id not found"}
  except Exception as e:
    return HTTPException(500,detail="Something went wring, try again!")

@router.post("/tasks",response_model=CreatedNewTask)
async def create_new_task(task:Task,current_user:User = Depends(get_current_user),db:Session = Depends(get_db)):
  try:
    nttba = select(User).where(User.user_id == current_user.user_id)
    user_found = db.execute(nttba).scalar_one_or_none()
    if not user_found: raise HTTPException(404,"detail=User not found")
    new_task = Tasks(
      task_name=task.task_name,
      is_completed=False,
      priority_level=task.priority_level,
      user_id=current_user.user_id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task
  except Exception as e:
    db.rollback()
    print(e)
    raise HTTPException(500,detail=str(e))

@router.delete("/tasks/{task_id}")
async def delete_a_task(task_id: int,current_user: User = Depends(get_current_user),db: Session = Depends(get_db)):
  try:
    utbs = select(Tasks).where(Tasks.user_id == current_user.user_id)
    user_tasks = db.execute(utbs).scalars().all()
    if user_tasks == [] : raise HTTPException(404,detail = "Task not found")
    for tasks in user_tasks:
      if tasks.task_id == task_id:
        stmt = delete(Tasks).where(Tasks.task_id == task_id)
        db.execute(stmt)
        db.commit()
        return {"task successfully altered"}   
  except Exception as e:
    db.rollback()
    return HTTPException(500, detail = "database operation failed! Try again")








