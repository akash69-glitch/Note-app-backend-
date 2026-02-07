from fastapi import Depends,HTTPException,APIRouter
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.schemas import User_Response,Create_user
from app.database import get_db
from app.models import User
from app.CRUD import get_user_by_email
from app.auth import hashing_password,get_current_user,verify_password,create_access_token

router=APIRouter(prefix='/user', tags=['User'])

@router.post('/register')
async def register(data: Create_user,db:AsyncSession=Depends(get_db)):
    check_user=await get_user_by_email(data.email,db)
    if check_user is None:
        new_user=User(
            username=data.username,
            email=data.email,
            password=await hashing_password(data.password),
            role="USER",
            status=True
        )
        token=await create_access_token({'sub':data.username})
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)
        return {
            "token": token,
            "token_type":'bearer',
            "User": {
                "name":new_user.username,
                "role":new_user.role
            }
        }
    raise HTTPException(status_code=400,detail='EMAIL ALREADY EXISTS')

@router.get('/alluser')
async def get_all_users(current_user:User=Depends(get_current_user),db:AsyncSession=Depends(get_db)):
    if current_user.role=='ADMIN':
        result=await db.execute(select(User))
        all_user=result.scalars().all()
        return {'users':all_user}
    raise HTTPException(status_code=401,detail='NEEDS ADMINISTRATIVE PERMISSION')