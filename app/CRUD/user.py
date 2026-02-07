from sqlalchemy.ext.asyncio import AsyncSession
from app.models import User
from app.auth import hashing_password,create_access_token
from sqlalchemy import select
from fastapi import HTTPException

async def register_user(data,db:AsyncSession):

    access_token=create_access_token({'sub':data.username})
    new_user=User(
        username=data.username,
        email=data.email,
        password=await hashing_password(data.password),
        role='USER',
        status=True
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return {
        "token": access_token,
        "token_type": "bearer",
        "user created": {
            "id": new_user.id,
            "username":new_user.username,
            "email":new_user.email,
            "role":new_user.role,
            "status":new_user.status
        }
    }

async def get_user_by_email(email,db:AsyncSession):
    find_user= await db.execute(
        select(User)
        .where(User.email==email)
    )
    try: 
        user=find_user.scalar_one_or_none()
    except Exception:
        return None
    return user

