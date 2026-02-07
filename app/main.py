from fastapi import FastAPI

from app.routers import auth,user,note
from app.database import engine,Base

app=FastAPI()

@app.on_event('startup')
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(auth)
app.include_router(note)
app.include_router(user)