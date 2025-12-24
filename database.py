

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-3ed2c4aa6251442ab2187d36cc96edb5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2MDk4MzYsInAiOnsicm9hIjp7Im5zIjpbImFlZmRkNjk5LTZhYjgtNGFkZC04OGUwLWZlODUzNDIwZDczYSJdfSwicnciOnsibnMiOlsiYWVmZGQ2OTktNmFiOC00YWRkLTg4ZTAtZmU4NTM0MjBkNzNhIl19fSwicmlkIjoiZTQzZmUwNWUtMTRlYy00N2UxLTkzM2YtY2NhMzdmMTQ5YjBiIn0.Z3wEV6868TDHx1CpRBjhJ4yNPyw80s1K32yqatxWe71-Icjvw1_Awa-45uE5P1wgCT1eDxh9FKO9gSRSwPt4DQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

