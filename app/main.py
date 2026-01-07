from fastapi import FastAPI
from app.api.v1.dbtest import router as db_test_router
from app.api.v1.users import router as user_router
from app.api.v1.roles import router as role_router
from app.api.v1.auth import router as auth_router
from app.api.v1.user_roles import router as user_roles_router
app = FastAPI()

app.include_router(db_test_router)

app.include_router(user_router)

app.include_router(role_router)

app.include_router(auth_router)

app.include_router(user_roles_router)
