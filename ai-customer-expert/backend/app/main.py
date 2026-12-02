from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.auth import router as auth_router
from app.core.dependencies import get_current_user
from app.models.user import User

# 1. Create FastAPI application
app = FastAPI(
    title="AI Customer Expert",
    description="Multi-tenant AI-powered customer support platform",
    version="1.0.0"
)


# 2. Register authentication router
app.include_router(auth_router)


# 3. Home endpoint
@app.get("/")
async def home():
    return {
        "message": "Welcome to AI Customer Expert!",
        "status": "Backend is running successfully"
    }


# 4. Health endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy"}


# 5. Database test endpoint
@app.get("/db-test")
async def test_database(db: Session = Depends(get_db)):
    try:
        result = db.execute(text("SELECT 1"))
        return {
            "message": "Database connected successfully!",
            "result": result.scalar()
        }
    except Exception as e:
        return {
            "message": "Database connection failed",
            "error": str(e)
        }

@app.get("/users/me")
async def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return {
        "message": "Authentication successful!",
        "user": {
            "id": current_user.id,
            "name": current_user.name,
            "email": current_user.email,
            "is_active": current_user.is_active
        }
    }