from sqlalchemy.orm import Session
from typing import List, Tuple, Dict, Any, Optional
from ..db import models
from ..schemas import schemas

def create_task(db: Session, creator_id: int, task_in: schemas.TaskCreate):
    task = models.Task(
        title=task_in.title,
        description=task_in.description,
        creator_id=creator_id,
        assignee_id=task_in.assignee_id
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def get_task(db: Session, task_id: int) -> Optional[Dict[str, Any]]:
    """
    Return a dict with task fields plus creator_name and assignee_name.
    """
    # left outer join to users table twice to get creator & assignee names
    q = (
        db.query(
            models.Task,
            models.User.alias("creator").username.label("creator_name"),
            models.User.alias("assignee").username.label("assignee_name")
        )
    )
    # Using SQLAlchemy's aliased users; but to keep compatibility across SQLAlchemy versions,
    # fall back to manual fetch if alias not available below.

    # Simple, portable approach:
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        return None

    creator = db.query(models.User).filter(models.User.id == task.creator_id).first() if task.creator_id else None
    assignee = db.query(models.User).filter(models.User.id == task.assignee_id).first() if task.assignee_id else None

    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "creator_id": task.creator_id,
        "creator_name": creator.username if creator else None,
        "assignee_id": task.assignee_id,
        "assignee_name": assignee.username if assignee else None,
        "created_at": task.created_at,
    }

def update_task(db: Session, task: models.Task, patch: schemas.TaskUpdate):
    if patch.title is not None:
        task.title = patch.title
    if patch.description is not None:
        task.description = patch.description
    if patch.completed is not None:
        task.completed = patch.completed
    if patch.assignee_id is not None:
        task.assignee_id = patch.assignee_id
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task: models.Task):
    db.delete(task)
    db.commit()
    return


def list_tasks(db: Session, skip: int = 0, limit: int = 10, search: Optional[str] = None) -> Tuple[List[Dict[str, Any]], int]:
    """
    Return (items, total_count). Items include creator_name and assignee_name.
    Supports optional 'search' to filter by task title.
    """
    q = db.query(models.Task)

    # apply search filter if provided (case-insensitive)
    if search:
        # using ilike for case-insensitive matching (works with most DBs)
        q = q.filter(models.Task.title.ilike(f"%{search}%"))

    total = q.count()
    tasks = q.order_by(models.Task.id).offset(skip).limit(limit).all()

    # batch fetch users to resolve names
    user_ids = set()
    for t in tasks:
        if t.creator_id:
            user_ids.add(t.creator_id)
        if t.assignee_id:
            user_ids.add(t.assignee_id)

    users_map = {}
    if user_ids:
        users = db.query(models.User).filter(models.User.id.in_(list(user_ids))).all()
        users_map = {u.id: u.username for u in users}

    items = []
    for task in tasks:
        items.append({
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed,
            "creator_id": task.creator_id,
            "creator_name": users_map.get(task.creator_id),
            "assignee_id": task.assignee_id,
            "assignee_name": users_map.get(task.assignee_id),
            "created_at": task.created_at,
        })

    return items, total