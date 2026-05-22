from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from datetime import datetime, timedelta

router = APIRouter(prefix="/api/auth", tags=["auth"])

class LoginRequest(BaseModel):
    email: str
    password: str

@router.post("/login")
async def mock_login(data: LoginRequest):
    """
    Temporary mock login for frontend testing.
    Simulates JWT-based authentication.
    """
    email = data.email
    password = data.password

    if email == "admin@example.com" and password == "admin123":
        role = "admin"
    elif email == "user@example.com" and password == "user123":
        role = "user"
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = f"fake-jwt-token-for-{email}"

    return {
        "access_token": token,
        "token_type": "bearer",
        "role": role,
        "expires_in": 3600,
        "user": {"email": email, "role": role, "login_time": datetime.utcnow().isoformat()}
    }
