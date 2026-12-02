from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import SECRET_KEY, ALGORITHM
from app.models.user import User


# HTTP Bearer Authentication
bearer_scheme = HTTPBearer()


# Get authenticated user
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db)
):

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        # 1. Extract JWT token
        token = credentials.credentials

        # 2. Decode JWT token
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        # 3. Extract user ID
        user_id = payload.get("sub")

        if user_id is None:
            raise credentials_exception

        # 4. Convert user ID to integer
        user_id = int(user_id)

    except (JWTError, ValueError):
        raise credentials_exception

    # 5. Find user in PostgreSQL
    user = db.get(User, user_id)

    if user is None:
        raise credentials_exception

    # 6. Check account status
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive"
        )

    # 7. Return authenticated user
    return user