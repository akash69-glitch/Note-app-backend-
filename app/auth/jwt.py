from jose import jwt,JWTError
from fastapi import HTTPException
from datetime import datetime,timedelta
from app.config import SECRET_KEY,ALGORITHM,ACCESS_TOKEN_EXPIRY_MINUTES


async def create_access_token(data: dict, expiry_in: timedelta| None=None)->str:
    to_encode=data.copy()
    expiry=datetime.utcnow()+(expiry_in or timedelta(minutes=5))
    to_encode.update({'exp':expiry})

    token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return token

async def decode_access_token(token:str)-> dict:
    try:
        payload=jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        user=payload.get('sub')
        if user is None:
            raise HTTPException(status_code=401,detail='INVALID TOKEN')
        return payload
    except JWTError:
        raise HTTPException(status_code=401,detail='SESSION TIME OUT')