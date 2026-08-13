import uuid

from sqlalchemy import TIMESTAMP, UUID, Boolean, Column, ForeignKey, Integer, Text, text

from .database import Base

class User(Base):
  __tablename__ = "users"
  name = Column(Text, nullable = False)
  user_id = Column(UUID(as_uuid=True),primary_key = True, default=uuid.uuid4)
  created_at = Column(TIMESTAMP(timezone = True),nullable = False,server_default=text('now()'))
  password = Column(Text, nullable=False)
  email = Column(Text, nullable=False, unique=True)

class Tasks(Base):
  __tablename__ = "tasks"
  task_name = Column(Text,nullable=False)
  is_completed = Column(Boolean, default=False)
  started_at = Column(TIMESTAMP(timezone = True),nullable = False,server_default=text('now()'))
  priority_level = Column(Integer,nullable=False)
  task_id = Column(Integer, primary_key=True)
  user_id = Column(UUID(as_uuid=True),ForeignKey("users.user_id"),nullable=False)

