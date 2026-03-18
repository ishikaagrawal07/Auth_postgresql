from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.future import select
from .database.database import engine, Base, AsyncSessionLocal
from .database.model import Role
from .module.auth.auth_controller import auth_router, user_router, admin_router, role_router

app = FastAPI(title="FastAPI Authentication System")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(admin_router)
app.include_router(role_router)

@app.on_event("startup")
async def startup_event():
    # 1. Create all tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # 2. Seed default roles
    async with AsyncSessionLocal() as db:
        for role_name in ["admin", "user"]:
            result = await db.execute(select(Role).filter(Role.name == role_name))
            if not result.scalars().first():
                new_role = Role(name=role_name, description=f"Default {role_name} role")
                db.add(new_role)
        await db.commit()

@app.get("/", tags=["Health"])
async def health_check():
    return {"status": "ok", "message": "Authentication System is running"}
