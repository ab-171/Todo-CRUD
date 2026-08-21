import pytest 
from folder.database import SessionLocal


@pytest.fixture
def db():
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close()