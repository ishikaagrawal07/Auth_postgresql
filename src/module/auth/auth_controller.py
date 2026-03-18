from typing import List
from uuid import UUID
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from ...database.database import get_db
from ...utils.jwt_utils import get_current_user, require_role
from ...database.model import User
from . import auth_service
from .auth_dto import (
    SignupRequest, LoginRequest, TokenResponse, RefreshRequest,
    ForgotPasswordRequest, ResetPasswordRequest, UserResponse,
    RoleCreateRequest, RoleUpdateRequest, RoleResponse, DeleteAccountRequest
)

# 1. Auth Router
auth_router = APIRouter(prefix="/auth", tags=["Authentication"])

@auth_router.post("/signup", status_code=status.HTTP_201_CREATED)
async def signup(request: SignupRequest, db: AsyncSession = Depends(get_db)):
    return await auth_service.signup(db, request)

@auth_router.get("/verify-email")
async def verify_email(token: str = Query(...), db: AsyncSession = Depends(get_db)):
    return await auth_service.verify_email(db, token)

@auth_router.post("/login", response_model=TokenResponse)
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    return await auth_service.login(db, request)

@auth_router.post("/refresh", response_model=TokenResponse)
async def refresh_token(request: RefreshRequest, db: AsyncSession = Depends(get_db)):
    return await auth_service.refresh_token(db, request)

@auth_router.post("/logout")
async def logout(refresh_token: str, db: AsyncSession = Depends(get_db)):
    return await auth_service.logout(db, refresh_token)

@auth_router.post("/forgot-password")
async def forgot_password(request: ForgotPasswordRequest, db: AsyncSession = Depends(get_db)):
    return await auth_service.forgot_password(db, request)

@auth_router.post("/reset-password")
async def reset_password(request: ResetPasswordRequest, db: AsyncSession = Depends(get_db)):
    return await auth_service.reset_password(db, request)

@auth_router.delete("/delete-account")
async def delete_account(request: DeleteAccountRequest, db: AsyncSession = Depends(get_db)):
    return await auth_service.delete_account(db, request)


# 2. User Router
user_router = APIRouter(prefix="/users", tags=["Users"])

@user_router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user


# 3. Admin Router
admin_router = APIRouter(prefix="/admin", tags=["Admin"])

@admin_router.get("/users", response_model=List[UserResponse])
async def list_users(
    db: AsyncSession = Depends(get_db), 
    admin: User = Depends(require_role("admin"))
):
    from sqlalchemy.future import select
    result = await db.execute(select(User))
    return result.scalars().all()


# 4. Role Router
role_router = APIRouter(prefix="/roles", tags=["Roles"])

@role_router.get("/", response_model=List[RoleResponse])
async def get_all_roles(db: AsyncSession = Depends(get_db)):
    return await auth_service.get_all_roles(db)

@role_router.get("/{role_id}", response_model=RoleResponse)
async def get_role(role_id: UUID, db: AsyncSession = Depends(get_db)):
    return await auth_service.get_role(db, role_id)

@role_router.post("/", response_model=RoleResponse, status_code=status.HTTP_201_CREATED)
async def create_role(
    request: RoleCreateRequest, 
    db: AsyncSession = Depends(get_db), 
    admin: User = Depends(require_role("admin"))
):
    return await auth_service.create_role(db, request)

@role_router.put("/{role_id}", response_model=RoleResponse)
async def update_role(
    role_id: UUID, 
    request: RoleUpdateRequest, 
    db: AsyncSession = Depends(get_db), 
    admin: User = Depends(require_role("admin"))
):
    return await auth_service.update_role(db, role_id, request)

@role_router.delete("/{role_id}")
async def delete_role(
    role_id: UUID, 
    db: AsyncSession = Depends(get_db), 
    admin: User = Depends(require_role("admin"))
):
    return await auth_service.delete_role(db, role_id)
