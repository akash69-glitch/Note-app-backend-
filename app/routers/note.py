from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter,HTTPException,Depends
from app.auth import get_current_user
from app.models import User,Note
from app.database import get_db
from app.schemas import Create_note
from app.CRUD import get_note,add_note

router=APIRouter(prefix='/user',tags=['Note'])

@router.get('/note')
async def get_user_note(current_user: User=Depends(get_current_user), db:AsyncSession=Depends(get_db)):
    notes=await get_note(current_user,db)
    if notes is None:
        return {
            'notes': notes,
            'message': 'you have no notes'
        }
    return{'notes': notes}

@router.post('/note')
async def create_note(data: Create_note,current_user: User=Depends(get_current_user), db:AsyncSession=Depends(get_db)):
    note=await add_note(data.title, data.content, current_user,db)
    return {
        'message':'note created successfully',
        'note':note
    }