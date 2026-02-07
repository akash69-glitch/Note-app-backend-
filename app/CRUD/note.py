from sqlalchemy.ext.asyncio import AsyncSession
from app.auth import get_current_user
from app.models import Note,User
from datetime import datetime
from .user import get_user_by_email
from sqlalchemy import select


async def add_note(title:str,content:str,current_user:User,db:AsyncSession):
    new_note=Note(
        title=title,
        content=content,
        owner_id=current_user.id,
        created_at=datetime.now()
    )
    db.add(new_note)
    await db.commit()
    await db.refresh(new_note)
    return new_note

async def get_note(current_user: User,db:AsyncSession):
    all_notes= await db.execute(
        select(Note)
        .where(Note.owner_id==current_user.id)
    )
    notes=all_notes.scalars().all()
    return notes

