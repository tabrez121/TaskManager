# # from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
# # from sqlalchemy.orm import relationship
# # from datetime import datetime
# # from app.db.database import Base

# # class User(Base):
# #     __tablename__ = "users"
# #     id = Column(Integer, primary_key=True, index=True)
# #     username = Column(String(150), unique=True, index=True, nullable=False)
# #     hashed_password = Column(String(256), nullable=False)
# #     role = Column(String(20), default="user", nullable=False)
# #     created_at = Column(DateTime, default=datetime.utcnow)

# #     created_tasks = relationship("Task", back_populates="creator", foreign_keys="Task.creator_id")
# #     assigned_tasks = relationship("Task", back_populates="assignee", foreign_keys="Task.assignee_id")

# # class Task(Base):
# #     __tablename__ = "tasks"
# #     id = Column(Integer, primary_key=True, index=True)
# #     title = Column(String(255), nullable=False)
# #     description = Column(String, nullable=True)
# #     status = Column(String(30), default="todo", nullable=False)
# #     creator_id = Column(Integer, ForeignKey("users.id"), nullable=False)
# #     assignee_id = Column(Integer, ForeignKey("users.id"), nullable=True)
# #     created_at = Column(DateTime, default=datetime.utcnow)
# #     updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# #     creator = relationship("User", back_populates="created_tasks", foreign_keys=[creator_id])
# #     assignee = relationship("User", back_populates="assigned_tasks", foreign_keys=[assignee_id])


# from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
# from sqlalchemy.orm import relationship
# from .database import Base

# class User(Base):
#     __tablename__ = "users"

#     id = Column(Integer, primary_key=True, index=True)
#     username = Column(String, unique=True, index=True, nullable=False)
#     password = Column(String, nullable=False)
#     role = Column(String, default="user")

#     tasks = relationship("Task", back_populates="owner")

# class Task(Base):
#     __tablename__ = "tasks"

#     id = Column(Integer, primary_key=True, index=True)
#     title = Column(String, index=True, nullable=False)
#     completed = Column(Boolean, default=False)

#     owner_id = Column(Integer, ForeignKey("users.id"))
#     owner = relationship("User", back_populates="tasks")


from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(150), unique=True, index=True, nullable=False)
    hashed_password = Column(String(256), nullable=False)
    role = Column(String(20), default="user", nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    created_tasks = relationship("Task", back_populates="creator", foreign_keys="Task.creator_id")
    assigned_tasks = relationship("Task", back_populates="assignee", foreign_keys="Task.assignee_id")

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    completed = Column(Boolean, default=False)
    creator_id = Column(Integer, ForeignKey("users.id"))
    assignee_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    creator = relationship("User", back_populates="created_tasks", foreign_keys=[creator_id])
    assignee = relationship("User", back_populates="assigned_tasks", foreign_keys=[assignee_id])
