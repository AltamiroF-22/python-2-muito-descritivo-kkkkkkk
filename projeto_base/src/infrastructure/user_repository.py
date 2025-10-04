"""
REPOSITÓRIO DE USUÁRIOS
========================

Este módulo implementa o padrão Repository para usuários,
seguindo o princípio de Inversão de Dependência (DIP) do SOLID.
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String, DateTime, Enum
from datetime import datetime

from src.infrastructure.database import Base
from src.domain.user_entity import User, UserRole, UserStatus


class UserModel(Base):
    """Modelo SQLAlchemy para usuários"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), nullable=False, default=UserRole.USER)
    status = Column(Enum(UserStatus), nullable=False, default=UserStatus.ACTIVE)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)


class UserRepositoryInterface(ABC):
    """
    Interface para repositório de usuários.
    
    Define o contrato que deve ser implementado por qualquer
    repositório de usuários, seguindo o princípio DIP.
    """
    
    @abstractmethod
    def create(self, user: User) -> User:
        """Cria um novo usuário"""
        pass
    
    @abstractmethod
    def get_by_id(self, user_id: int) -> Optional[User]:
        """Busca usuário por ID"""
        pass
    
    @abstractmethod
    def get_by_email(self, email: str) -> Optional[User]:
        """Busca usuário por email"""
        pass
    
    @abstractmethod
    def list_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Lista usuários com paginação"""
        pass
    
    @abstractmethod
    def update(self, user: User) -> User:
        """Atualiza um usuário"""
        pass
    
    @abstractmethod
    def delete(self, user_id: int) -> bool:
        """Remove um usuário"""
        pass


class UserRepository(UserRepositoryInterface):
    """
    Implementação concreta do repositório de usuários usando SQLAlchemy.
    
    Esta classe implementa a interface UserRepositoryInterface,
    fornecendo persistência de dados para usuários.
    """
    
    def __init__(self, db: Session):
        """
        Inicializa o repositório.
        
        Args:
            db: Sessão do banco de dados
        """
        self.db = db
    
    def _model_to_entity(self, model: UserModel) -> User:
        """Converte modelo SQLAlchemy para entidade de domínio"""
        return User(
            id=model.id,
            name=model.name,
            email=model.email,
            password_hash=model.password_hash,
            role=model.role,
            status=model.status,
            created_at=model.created_at,
            updated_at=model.updated_at
        )
    
    def _entity_to_model(self, user: User) -> UserModel:
        """Converte entidade de domínio para modelo SQLAlchemy"""
        return UserModel(
            id=user.id,
            name=user.name,
            email=user.email,
            password_hash=user.password_hash,
            role=user.role,
            status=user.status,
            created_at=user.created_at,
            updated_at=user.updated_at
        )
    
    def create(self, user: User) -> User:
        """
        Cria um novo usuário no banco de dados.
        
        Args:
            user: Entidade User a ser criada
        
        Returns:
            User: Usuário criado com ID atualizado
        """
        db_user = UserModel(
            name=user.name,
            email=user.email,
            password_hash=user.password_hash,
            role=user.role,
            status=user.status
        )
        
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        
        return self._model_to_entity(db_user)
    
    def get_by_id(self, user_id: int) -> Optional[User]:
        """
        Busca usuário por ID.
        
        Args:
            user_id: ID do usuário
        
        Returns:
            Optional[User]: Usuário encontrado ou None
        """
        db_user = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        return self._model_to_entity(db_user) if db_user else None
    
    def get_by_email(self, email: str) -> Optional[User]:
        """
        Busca usuário por email.
        
        Args:
            email: Email do usuário
        
        Returns:
            Optional[User]: Usuário encontrado ou None
        """
        db_user = self.db.query(UserModel).filter(UserModel.email == email).first()
        return self._model_to_entity(db_user) if db_user else None
    
    def list_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        """
        Lista usuários com paginação.
        
        Args:
            skip: Número de registros para pular
            limit: Número máximo de registros a retornar
        
        Returns:
            List[User]: Lista de usuários
        """
        db_users = self.db.query(UserModel).offset(skip).limit(limit).all()
        return [self._model_to_entity(db_user) for db_user in db_users]
    
    def update(self, user: User) -> User:
        """
        Atualiza um usuário no banco de dados.
        
        Args:
            user: Entidade User com dados atualizados
        
        Returns:
            User: Usuário atualizado
        """
        db_user = self.db.query(UserModel).filter(UserModel.id == user.id).first()
        if db_user:
            db_user.name = user.name
            db_user.email = user.email
            db_user.role = user.role
            db_user.status = user.status
            db_user.updated_at = datetime.now()
            
            self.db.commit()
            self.db.refresh(db_user)
            
            return self._model_to_entity(db_user)
        
        raise ValueError(f"Usuário com ID {user.id} não encontrado")
    
    def delete(self, user_id: int) -> bool:
        """
        Remove um usuário do banco de dados.
        
        Args:
            user_id: ID do usuário a ser removido
        
        Returns:
            bool: True se removido com sucesso, False caso contrário
        """
        db_user = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        if db_user:
            self.db.delete(db_user)
            self.db.commit()
            return True
        
        return False