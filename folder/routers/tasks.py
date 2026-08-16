from fastapi import APIRouter,Depends, HTTPException
from sqlalchemy import insert, update
from folder.schemas import Task
from folder.database import get_db
from sqlalchemy.orm import Session
from folder.models import Tasks, User
from oauth2 import get_current_user

router = APIRouter()

@router.post("/add-task")
async def add_new_task(task:Task,current_user:User = Depends(get_current_user),db:Session = Depends(get_db)):
  try:
    nttbi = insert(Tasks).values(
    task_name=task.task_name,
    priority_level=task.priority_level,
    user_id=current_user.user_id
    )
    db.execute(nttbi)
    db.commit()
    return {"Success" : "Added task successsfully"}
  except Exception as e:
    db.rollback()
    raise HTTPException(500,detail=str(e))


@router.get("/tasks")
def get_tasks(current_user:User = Depends(get_current_user),db:Session = Depends(get_db)):
  try:
    utts = db.select(Tasks).where(Tasks.user_id == current_user.user_id)
    user_tasks = db.execute(utts).all()
    if user_tasks is None: return{"Tasks": "No tasks for the given user found"}
    return user_tasks
  except Exception as e:
    return {"Error"}

@router.patch("/tasks/{task_id_given}")
async def update_task(updated_task:TaskUpdate, task_id_given:int, current_user:User = Depends(get_current_user),db:Session = Depends(get_db)):
  try:
    utbs = select(Tasks).where(Task.user_id == current_user.user_id)
    user_tasks = db.execute(utbs).scalars().all()
    if user_tasks == [] : return {"Given user has no tasks"}
    task_altered = 0
    for t in user_tasks:
      if t.user_id == task_id_give:
        t = updated_task.model_dump(exclude_unset=True)
        task_altered = 1
    if task_altered: return{"task successfully updated!"}
    else: return{"Failed! gicen task id not found"}
  except Exception as e:
    return HTTPException(500,detail="Something went wring, try again!")

@router.post("/tasks",response_model=CreatedNewTask)
async def create_new_task(task:NewTask,current_user:User = Depends(get_current_user),db:Session = Depends(get_db)):
  try:
    nttba = select(User).where(User.user_id == current_user.user_id)
    user_found = db.execute(nttba).scalar_one_or_none()
    if not user_found: raise HTTPException(404,"detail=User not found")
    inut = insert(Tasks).values(title = task.title, completed = task.completed)
    new_task = db.execute(inut)
    db.commit()
    return{"successfully added new task": new_task}
  except Error as e:
    raise HTTPException(500,detail="Something went wrong, try again")

@router.delete("tasks/{task_id}")
async def delete_a_task(task_id: int,current_user: User = Depends(get_current_user),db: Session = Depends(get_db)):
  try:
    utbs = select(Tasks).where(Task.user_id == current_user.user_id)
    user_tasks = db.execute(utbs).scalar().all()
    if user_tasks == [] : raise HTTPException(404,detail = "Task not found")
    flag = 0
    for tasks in user_tasks:
      if tasks.task_id == task_id
      stmt = delete(Task).where(Task.task_id == task_id)
      db.execute(stmt)
      db.commit()
      return {"task successfully altered"}
      flag = 1
    if flag == 0: raise HTTPException(404,detail="Task doesnt exist!")
  except Exception as e:
    db.rollback()
    return HTTPException(500, detail = "database operation failed! Try again")








