from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from ..db import database, models
from ..schemas import schemas
from ..services import task_service, user_service
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from ..core.config import settings
from ..schemas import schemas as sch

router = APIRouter(prefix="/tasks", tags=["tasks"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(db: Session = Depends(database.get_db), token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials")
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials")
    user = user_service.get_user_by_username(db, username)
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user


@router.post("", response_model=sch.TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(task_in: schemas.TaskCreate, db: Session = Depends(database.get_db), current=Depends(get_current_user)):
    # validate assignee if provided
    if task_in.assignee_id:
        assignee = user_service.get_user(db, task_in.assignee_id)
        if not assignee:
            raise HTTPException(status_code=400, detail="Assignee not found")

    # create task (returns ORM Task)
    orm_task = task_service.create_task(db, creator_id=current.id, task_in=task_in)

    # fetch enriched representation (dict with creator_name, assignee_name)
    enriched = task_service.get_task(db, orm_task.id)
    # if service returns ORM instead, normalize:
    if enriched is None:
        # fallback: build dict manually
        creator = user_service.get_user(db, orm_task.creator_id) if orm_task.creator_id else None
        assignee = user_service.get_user(db, orm_task.assignee_id) if orm_task.assignee_id else None
        enriched = {
            "id": orm_task.id,
            "title": orm_task.title,
            "description": orm_task.description,
            "completed": orm_task.completed,
            "creator_id": orm_task.creator_id,
            "creator_name": creator.username if creator else None,
            "assignee_id": orm_task.assignee_id,
            "assignee_name": assignee.username if assignee else None,
            "created_at": orm_task.created_at,
        }

    return enriched


@router.get("", response_model=sch.PaginatedTasks)

@router.get("", response_model=sch.PaginatedTasks)
def list_tasks(skip: int = 0, limit: int = 10, q: Optional[str] = None, db: Session = Depends(database.get_db), current=Depends(get_current_user)):
    # Call service with optional search query
    result = task_service.list_tasks(db, skip=skip, limit=limit, search=q)
    if isinstance(result, tuple) and len(result) == 2:
        items, total = result
    else:
        items = result if isinstance(result, list) else []
        total = len(items)

    # items are dicts (with creator_name/assignee_name)
    return {"items": items, "total": total}


@router.get("/{task_id}", response_model=sch.TaskOut)
def get_task(task_id: int, db: Session = Depends(database.get_db), current=Depends(get_current_user)):
    raw = task_service.get_task(db, task_id)
    if not raw:
        raise HTTPException(status_code=404, detail="Task not found")

    # raw may be dict (enriched) or ORM
    # check permission using underlying ORM if needed
    if isinstance(raw, dict):
        creator_id = raw.get("creator_id")
        assignee_id = raw.get("assignee_id")
    else:
        creator_id = getattr(raw, "creator_id", None)
        assignee_id = getattr(raw, "assignee_id", None)

    if current.role != "admin" and current.id not in (creator_id, assignee_id):
        raise HTTPException(status_code=403, detail="Not authorized to view this task")

    # If we have an ORM object, convert to enriched dict
    if not isinstance(raw, dict):
        creator = db.query(models.User).filter(models.User.id == creator_id).first() if creator_id else None
        assignee = db.query(models.User).filter(models.User.id == assignee_id).first() if assignee_id else None
        raw = {
            "id": getattr(raw, "id", None),
            "title": getattr(raw, "title", None),
            "description": getattr(raw, "description", None),
            "completed": getattr(raw, "completed", False),
            "creator_id": creator_id,
            "creator_name": creator.username if creator else None,
            "assignee_id": assignee_id,
            "assignee_name": assignee.username if assignee else None,
            "created_at": getattr(raw, "created_at", None),
        }

    return raw


@router.put("/{task_id}", response_model=sch.TaskOut)
def update_task(task_id: int, patch: schemas.TaskUpdate, db: Session = Depends(database.get_db), current=Depends(get_current_user)):
    # fetch underlying ORM for permission checks
    orm_task = task_service.get_task(db, task_id)
    if not orm_task:
        raise HTTPException(status_code=404, detail="Task not found")

    # If service returned dict, extract ids, else treat as ORM
    if isinstance(orm_task, dict):
        creator_id = orm_task.get("creator_id")
        assignee_id = orm_task.get("assignee_id")
        # get ORM to pass to update_task
        orm = db.query(models.Task).filter(models.Task.id == task_id).first()
        if not orm:
            raise HTTPException(status_code=404, detail="Task not found")
        orm_task_obj = orm
    else:
        creator_id = getattr(orm_task, "creator_id", None)
        assignee_id = getattr(orm_task, "assignee_id", None)
        orm_task_obj = orm_task

    # permission rules:
    if current.role != "admin" and current.id != creator_id:
        if current.id == assignee_id:
            allowed = (patch.completed is not None) and (patch.title is None and patch.description is None and patch.assignee_id is None)
            if not allowed:
                raise HTTPException(status_code=403, detail="Assignee can only mark completed/uncompleted")
        else:
            raise HTTPException(status_code=403, detail="Not authorized to update this task")

    # validate assignee id if provided
    if patch.assignee_id:
        assignee = user_service.get_user(db, patch.assignee_id)
        if not assignee:
            raise HTTPException(status_code=400, detail="Assignee not found")

    # perform update (service expects ORM object for update)
    updated = task_service.update_task(db, orm_task_obj, patch)

    # return enriched representation
    enriched = task_service.get_task(db, updated.id)
    if enriched is None:
        creator = user_service.get_user(db, updated.creator_id) if updated.creator_id else None
        assignee = user_service.get_user(db, updated.assignee_id) if updated.assignee_id else None
        enriched = {
            "id": updated.id,
            "title": updated.title,
            "description": updated.description,
            "completed": updated.completed,
            "creator_id": updated.creator_id,
            "creator_name": creator.username if creator else None,
            "assignee_id": updated.assignee_id,
            "assignee_name": assignee.username if assignee else None,
            "created_at": updated.created_at,
        }

    return enriched


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(database.get_db), current=Depends(get_current_user)):
    # fetch ORM to check permission
    orm = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not orm:
        raise HTTPException(status_code=404, detail="Task not found")
    if current.role != "admin" and current.id != orm.creator_id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this task")
    task_service.delete_task(db, orm)
    return
