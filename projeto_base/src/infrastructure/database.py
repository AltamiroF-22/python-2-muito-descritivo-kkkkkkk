"""
CONFIGURAÇÃO DO BANCO DE DADOS
==============================

Este módulo configura a conexão com o banco de dados usando SQLAlchemy,
seguindo o padrão Repository e princípios SOLID.
"""

from sqlalchemy import create_engine, MetaData
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator
import os

# Configurações do banco
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./projeto_base.db")

# Engine do SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    echo=False,  # Logs SQL queries em desenvolvimento
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {}
)

# SessionLocal para criar sessões do banco
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para modelos ORM
Base = declarative_base()

# Metadata para migrations
metadata = MetaData()


def get_db() -> Generator[Session, None, None]:
    """
    Dependency para obter sessão do banco de dados.
    Implementa o padrão de injeção de dependência.
    
    Yields:
        Session: Sessão do SQLAlchemy
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables() -> None:
    """Cria todas as tabelas no banco de dados"""
    Base.metadata.create_all(bind=engine)


def drop_tables() -> None:
    """Remove todas as tabelas do banco de dados"""
    Base.metadata.drop_all(bind=engine)