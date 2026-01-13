from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User
from app.core.security import create_access_token, verify_password, verify_token, hash_password
from app.core.database import get_db
from app.crud.user import get_user_by_email
from app.schemas.user import UserCreate
from app.crud import user as user_crud

router = APIRouter(prefix="/auth", tags=["Auth"])


from fastapi.security import OAuth2PasswordRequestForm

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = get_user_by_email(db, form_data.username)

    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    token = create_access_token({"sub": str(user.id)})

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "roles": [role.name for role in user.roles]
        },
    }

from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

@router.get("/me")
def me(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    payload = verify_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")

    user_id = int(payload.get("sub"))

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    roles = [role.name for role in user.roles]
    primary_role = roles[0] if roles else None

    return {
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "roles": roles
        },
        "role": primary_role
    }

@router.post("/signup")
def signup(
    data: UserCreate,
    db: Session = Depends(get_db)
):
    # create user using existing CRUD
    user = user_crud.create_user(db, data)

    # generate JWT
    token = create_access_token({"sub": str(user.id)})

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "roles": []  # no roles on signup
        }
    }



