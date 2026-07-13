from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "postgresql://postgres:mErcUry%407539@192.168.166.84:5432/TestDB"

#DATABASE_URL = "postgresql+asyncpg://postgres:mErcUry%407539@192.168.166.84:5432/qiwatch_local"

engine = create_engine(
    DATABASE_URL,
    echo=True,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()