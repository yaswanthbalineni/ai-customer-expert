from pydantic import BaseModel, EmailStr, Field


# Signup request
class SignupRequest(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    business_name: str = Field(min_length=2, max_length=150)


# Login request
class LoginRequest(BaseModel):
    email: EmailStr
    password: str


# User response
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    is_active: bool

    model_config = {"from_attributes": True}


# Token response
class TokenResponse(BaseModel):
    access_token: str
    token_type: str


# Signup response
class SignupResponse(BaseModel):
    user: UserResponse
    access_token: str
    token_type: str = "bearer"


# Login response
class LoginResponse(BaseModel):
    user: UserResponse
    access_token: str
    token_type: str = "bearer"