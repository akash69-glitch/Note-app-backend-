from fastapi.security import HTTPAuthorizationCredentials,HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from fastapi import Depends,HTTPException
from .jwt import decode_access_token
from app.models import User
from sqlalchemy import select

security=HTTPBearer()

async def get_current_user(credentials:HTTPAuthorizationCredentials=Depends(security),db:AsyncSession=Depends(get_db)):
    token=credentials.credentials
    payload=await decode_access_token(token)
    username=payload.get('sub')
    if username is None:
        raise HTTPException(status_code=401,detail='INVALID TOKEN')
    find_user=await db.execute(
        select(User)
        .where(User.username==username)
    )
    try:
        current_user=find_user.scalar_one()
    except Exception:
        raise HTTPException(status_code=401,detail='USERNAME DOSENT EXISTS')
    return current_user