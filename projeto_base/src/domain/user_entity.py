"""
ENTIDADES DE DOMÍNIO - USER
===========================

Este módulo define as entidades de domínio relacionadas a usuários,
seguindo os princípios de Domain Driven Design (DDD) e Clean Architecture.
"""

from dataclasses import dataclass
from typing import Optional
from datetime import datetime
from enum import Enum


class UserRole(Enum):
    """Enum para roles de usuário"""
    ADMIN = "admin"
    USER = "user"
    MODERATOR = "moderator"


class UserStatus(Enum):
    """Enum para status de usuário"""
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"


@dataclass
class User:
    """
    Entidade de domínio User.
    
    Esta classe representa a entidade de usuário no domínio da aplicação,
    contendo apenas lógica de negócio e sem dependências de infraestrutura.
    """
    id: Optional[int]
    name: str
    email: str
    password_hash: str
    role: UserRole
    status: UserStatus
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Validações após inicialização"""
        if not self.name or len(self.name.strip()) < 2:
            raise ValueError("Nome deve ter pelo menos 2 caracteres")
        
        if not self.email or "@" not in self.email:
            raise ValueError("Email inválido")
        
        if not self.password_hash:
            raise ValueError("Hash da senha é obrigatório")
    
    def is_active(self) -> bool:
        """Verifica se o usuário está ativo"""
        return self.status == UserStatus.ACTIVE
    
    def is_admin(self) -> bool:
        """Verifica se o usuário é administrador"""
        return self.role == UserRole.ADMIN
    
    def can_moderate(self) -> bool:
        """Verifica se o usuário pode moderar"""
        return self.role in [UserRole.ADMIN, UserRole.MODERATOR]
    
    def activate(self) -> None:
        """Ativa o usuário"""
        self.status = UserStatus.ACTIVE
        self.updated_at = datetime.now()
    
    def suspend(self) -> None:
        """Suspende o usuário"""
        self.status = UserStatus.SUSPENDED
        self.updated_at = datetime.now()
    
    def to_dict(self) -> dict:
        """Converte para dicionário (sem dados sensíveis)"""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "role": self.role.value,
            "status": self.status.value,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }


@dataclass
class CreateUserRequest:
    """Request para criação de usuário"""
    name: str
    email: str
    password: str
    role: UserRole = UserRole.USER
    
    def validate(self) -> list[str]:
        """Valida os dados do request"""
        errors = []
        
        if not self.name or len(self.name.strip()) < 2:
            errors.append("Nome deve ter pelo menos 2 caracteres")
        
        if not self.email or "@" not in self.email:
            errors.append("Email inválido")
        
        if not self.password or len(self.password) < 8:
            errors.append("Senha deve ter pelo menos 8 caracteres")
        
        return errors


@dataclass
class UpdateUserRequest:
    """Request para atualização de usuário"""
    name: Optional[str] = None
    email: Optional[str] = None
    role: Optional[UserRole] = None
    status: Optional[UserStatus] = None
    
    def validate(self) -> list[str]:
        """Valida os dados do request"""
        errors = []
        
        if self.name is not None and (not self.name or len(self.name.strip()) < 2):
            errors.append("Nome deve ter pelo menos 2 caracteres")
        
        if self.email is not None and (not self.email or "@" not in self.email):
            errors.append("Email inválido")
        
        return errors