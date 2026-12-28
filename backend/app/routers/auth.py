from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy.orm import Session

from backend.app.database.session import get_db

from backend.app.models.identity import User

from backend.app.schemas.auth import (
    UserCreate,
    UserPublic,
    Token
)

from backend.app.services.auth import (
    authenticate_user,
    create_user,
    DuplicateUserError
)

from backend.app.core.security import create_access_token

from backend.app.core.dependencies import (
    get_current_user,
    require_admin
)


router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserPublic,
    status_code=status.HTTP_201_CREATED
)
def register(
    data: UserCreate,
    db: Annotated[Session, Depends(get_db)],
    admin: Annotated[User, Depends(require_admin)]
):

    try:
        return create_user(db, data)

    except DuplicateUserError:

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )


@router.post(
    "/login",
    response_model=Token
)
def login(
    form_data: Annotated[
        OAuth2PasswordRequestForm,
        Depends()
    ],
    db: Annotated[Session, Depends(get_db)]
):

    user = authenticate_user(
        db,
        form_data.username,
        form_data.password
    )

    if user is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = create_access_token(user.id)

    return Token(
        access_token=access_token
    )


@router.get(
    "/me",
    response_model=UserPublic
)
def read_current_user(
    current_user: Annotated[
        User,
        Depends(get_current_user)
    ]
):

    return current_user