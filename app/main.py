from fastapi import FastAPI
from app.api.v1.dbtest import router as db_test_router
from app.api.v1.users import router as user_router
from app.api.v1.roles import router as role_router
from app.core.database import test_db_connection, Base, engine
from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole
app = FastAPI()

@app.on_event("startup")
def startup():
    test_db_connection()
    Base.metadata.create_all(bind=engine)
app.include_router(db_test_router)

app.include_router(user_router)

app.include_router(role_router)
