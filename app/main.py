from fastapi import FastAPI
from app.api.v1.dbtest import router as db_test_router
from app.api.v1.users import router as user_router
from app.api.v1.roles import router as role_router
from app.api.v1.auth import router as auth_router
from app.api.v1.user_roles import router as user_roles_router
from app.api.v1.project import router as project_router
from app.api.v1.task import router as task_router
from app.api.v1.comment import router as comment_router
from app.api.v1.audit_log import router as audit_log_router
from fastapi.middleware.cors import CORSMiddleware




app = FastAPI()

app.include_router(db_test_router)

app.include_router(user_router)

app.include_router(role_router)

app.include_router(auth_router)

app.include_router(user_roles_router)

app.include_router(project_router)

app.include_router(task_router)

app.include_router(comment_router)

app.include_router(audit_log_router)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080","http://0.0.0.0:8080","http://127.0.0.1:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


