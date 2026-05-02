

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a276eef9178c42aca5e3310e3a851cee-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc3MjQ4NTEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlOGE4LTY5MDEtN2NlMi04NmE2LTA0YTRkMmQzYTE1MSJdfSwicnciOnsibnMiOlsiMDE5ZGU4YTgtNjkwMS03Y2UyLTg2YTYtMDRhNGQyZDNhMTUxIl19fSwicmlkIjoiMzZhN2ZkZjItMjdhNi00MDk0LWE2NDYtZmFjNTEyMTk3NmU2In0.ywqnOTHumGnzkAHekD9n8aXTj8FFPImzBzH5GVoGG2yzfWecY45I_sG9iwarmrJ4tAXqe4iF_h4o50GHKuzOBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

