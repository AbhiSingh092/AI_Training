# Import pks


import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase,sessionmaker
from sqlalchemy.engine import URL


load_dotenv()

class Base(DeclarativeBase):
    pass

database_url=URL.create(
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=int(os.getenv("DB_PORT","3306")),
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    drivername="mysql+pymysql"

)


engine=create_engine(database_url)
sessionLocal=sessionmaker(
    bind=engine,
    autoflush=False,
)


def get_db():
    db=sessionLocal()
    try:
        yield db
    finally:
        db.close()


