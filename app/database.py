from sqlalchemy.orm import DeclarativeBase,mapped_column,Mapped
from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession,async_sessionmaker
from app.config import DATABASE_URL

engine=create_async_engine(DATABASE_URL)

class Base(DeclarativeBase):
    id: Mapped[int]= mapped_column(primary_key=True)

session=async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

async def get_db():
    async with session() as db:
        yield db
