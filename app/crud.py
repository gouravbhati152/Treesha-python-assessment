from sqlalchemy.orm import Session
from app import model, schemas

VALID_PRIORITIES = {"low", "medium", "high"}

def create_task(db: Session, task: schemas.TaskCreate):
    if task.priority not in VALID_PRIORITIES:
        raise ValueError("Invalid priority")

    db_task = model.Task(**task.dict())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def get_tasks(db: Session, status=None, priority=None):
    query = db.query(model.Task)

    if status:
        query = query.filter(model.Task.status == status)
    if priority:
        query = query.filter(model.Task.priority == priority)

    return query.all()


def get_task(db: Session, task_id: int):
    return db.query(model.Task).filter(model.Task.id == task_id).first()


def update_task(db: Session, task_id: int, updates: schemas.TaskUpdate):
    task = get_task(db, task_id)
    if not task:
        return None

    for key, value in updates.dict(exclude_unset=True).items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int):
    task = get_task(db, task_id)
    if not task:
        return None

    db.delete(task)
    db.commit()
    return task
