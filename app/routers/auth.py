from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas import Token,login
from app.database import get_db
from app.CRUD import get_user_by_email
from app.auth import verify_password,create_access_token

router=APIRouter(prefix='/auth', tags=['Auth'])

@router.post('/login',response_model=Token)
async def login_user(data: login, db:AsyncSession=Depends(get_db)):
    user=await get_user_by_email(data.email,db)
    if user is None:
        raise HTTPException(status_code=401,detail='WRONG EMAIL ID')
    if await verify_password(data.password,user.password) is False:
        raise HTTPException(status_code=401,detail='WRONG PASSWORD')
    token=await create_access_token({'sub':user.username})
    return {
        'token': token,
        'token_type': "bearer"
    }
    