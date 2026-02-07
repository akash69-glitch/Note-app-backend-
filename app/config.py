from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL=os.getenv("DATABASE_URL")
SECRET_KEY=os.getenv("SECRET_KEY")
ALGORITHM =os.getenv("ALGORITHM , HS256")
ACCESS_TOKEN_EXPIRY_MINUTES=int(os.getenv("ACCES_TOKEN_EXPIRY_MINUTES", 30))