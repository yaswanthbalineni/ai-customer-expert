from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
import re
import secrets

from app.core.database import get_db
from app.core.security import (
    hash_password,
    create_access_token,
    verify_password
)

from app.models.user import User
from app.models.business import Business
from app.models.business_membership import BusinessMembership

from app.schemas.auth import (
    SignupRequest,
    SignupResponse,
    LoginRequest,
    LoginResponse,
    UserResponse
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# ==========================================
# SIGNUP API
# ==========================================

@router.post(
    "/signup",
    response_model=SignupResponse,
    status_code=status.HTTP_201_CREATED
)
async def signup(
    request: SignupRequest,
    db: Session = Depends(get_db)
):

    # 1. Normalize email
    email = str(request.email).strip().lower()

    # 2. Check whether email already exists
    existing_user = db.scalar(
        select(User).where(User.email == email)
    )

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email is already registered"
        )

    # 3. Generate unique business slug
    base_slug = re.sub(
        r"[^a-z0-9]+",
        "-",
        request.business_name.lower()
    ).strip("-")

    business_slug = f"{base_slug}-{secrets.token_hex(4)}"

    try:

        # 4. Create business
        business = Business(
            name=request.business_name,
            slug=business_slug
        )

        db.add(business)
        db.flush()

        # 5. Create user
        user = User(
            name=request.name,
            email=email,
            password_hash=hash_password(request.password),
            is_active=True
        )

        db.add(user)
        db.flush()

        # 6. Create business membership
        membership = BusinessMembership(
            business_id=business.id,
            user_id=user.id,
            role="ADMIN"
        )

        db.add(membership)

        # 7. Save database changes
        db.commit()

        db.refresh(user)

        # 8. Generate JWT token
        access_token = create_access_token({
            "sub": str(user.id),
            "business_id": business.id,
            "role": "ADMIN"
        })

        # 9. Return response
        return SignupResponse(
            user=UserResponse.model_validate(user),
            access_token=access_token
        )

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email or business information conflicts with existing data"
        )

    except Exception:
        db.rollback()
        raise


# ==========================================
# LOGIN API
# ==========================================

@router.post(
    "/login",
    response_model=LoginResponse
)
async def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):

    # 1. Normalize email
    email = str(request.email).strip().lower()

    # 2. Find user
    user = db.scalar(
        select(User).where(User.email == email)
    )

    # 3. Verify email and password
    if not user or not verify_password(
        request.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # 4. Check account status
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive"
        )

    # 5. Find business membership
    membership = db.scalar(
        select(BusinessMembership).where(
            BusinessMembership.user_id == user.id
        )
    )

    if not membership:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User is not associated with any business"
        )

    # 6. Generate JWT token
    access_token = create_access_token({
        "sub": str(user.id),
        "business_id": membership.business_id,
        "role": membership.role
    })

    # 7. Return login response
    return LoginResponse(
        user=UserResponse.model_validate(user),
        access_token=access_token
    )