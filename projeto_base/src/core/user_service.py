"""
SERVIÇO DE USUÁRIOS - LÓGICA DE NEGÓCIO
========================================

Este módulo implementa a lógica de negócio relacionada a usuários,
seguindo os princípios SOLID e Clean Architecture.
"""

from typing import List, Optional
from hashlib import sha256

from src.domain.user_entity import (
    User, CreateUserRequest, UpdateUserRequest, 
    UserRole, UserStatus
)
from src.infrastructure.user_repository import UserRepositoryInterface


class UserService:
    """
    Serviço responsável pela lógica de negócio de usuários.
    
    Implementa o Single Responsibility Principle (SRP) - apenas lógica de usuários.
    Depende de abstrações (DIP) - usa UserRepositoryInterface.
    """
    
    def __init__(self, user_repository: UserRepositoryInterface):
        """
        Inicializa o serviço com injeção de dependência.
        
        Args:
            user_repository: Repositório de usuários (abstração)
        """
        self.user_repository = user_repository
    
    def _hash_password(self, password: str) -> str:
        """
        Gera hash da senha.
        
        Args:
            password: Senha em texto puro
        
        Returns:
            str: Hash da senha
        """
        return sha256(password.encode()).hexdigest()
    
    def _validate_unique_email(self, email: str, exclude_id: Optional[int] = None) -> None:
        """
        Valida se o email é único.
        
        Args:
            email: Email a ser validado
            exclude_id: ID a ser excluído da validação (para updates)
        
        Raises:
            ValueError: Se o email já existe
        """
        existing_user = self.user_repository.get_by_email(email)
        if existing_user and existing_user.id != exclude_id:
            raise ValueError(f"Email {email} já está em uso")
    
    def create_user(self, request: CreateUserRequest) -> User:
        """
        Cria um novo usuário.
        
        Args:
            request: Dados do usuário a ser criado
        
        Returns:
            User: Usuário criado
        
        Raises:
            ValueError: Se os dados são inválidos
        """
        # Validação dos dados
        errors = request.validate()
        if errors:
            raise ValueError(f"Dados inválidos: {', '.join(errors)}")
        
        # Validação de email único
        self._validate_unique_email(request.email)
        
        # Criação da entidade
        user = User(
            id=None,
            name=request.name.strip(),
            email=request.email.lower().strip(),
            password_hash=self._hash_password(request.password),
            role=request.role,
            status=UserStatus.ACTIVE
        )
        
        # Persistência
        return self.user_repository.create(user)
    
    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """
        Busca usuário por ID.
        
        Args:
            user_id: ID do usuário
        
        Returns:
            Optional[User]: Usuário encontrado ou None
        """
        if user_id <= 0:
            return None
        
        return self.user_repository.get_by_id(user_id)
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        """
        Busca usuário por email.
        
        Args:
            email: Email do usuário
        
        Returns:
            Optional[User]: Usuário encontrado ou None
        """
        if not email or "@" not in email:
            return None
        
        return self.user_repository.get_by_email(email.lower().strip())
    
    def list_users(self, skip: int = 0, limit: int = 100) -> List[User]:
        """
        Lista usuários com paginação.
        
        Args:
            skip: Número de registros para pular
            limit: Número máximo de registros a retornar
        
        Returns:
            List[User]: Lista de usuários
        """
        # Validação dos parâmetros
        skip = max(0, skip)
        limit = min(1000, max(1, limit))  # Máximo 1000 registros
        
        return self.user_repository.list_all(skip=skip, limit=limit)
    
    def update_user(self, user_id: int, request: UpdateUserRequest) -> Optional[User]:
        """
        Atualiza um usuário.
        
        Args:
            user_id: ID do usuário
            request: Dados para atualização
        
        Returns:
            Optional[User]: Usuário atualizado ou None se não encontrado
        
        Raises:
            ValueError: Se os dados são inválidos
        """
        # Busca o usuário existente
        user = self.user_repository.get_by_id(user_id)
        if not user:
            return None
        
        # Validação dos dados
        errors = request.validate()
        if errors:
            raise ValueError(f"Dados inválidos: {', '.join(errors)}")
        
        # Atualização dos campos
        if request.name is not None:
            user.name = request.name.strip()
        
        if request.email is not None:
            email = request.email.lower().strip()
            self._validate_unique_email(email, exclude_id=user_id)
            user.email = email
        
        if request.role is not None:
            user.role = request.role
        
        if request.status is not None:
            user.status = request.status
        
        # Persistência
        return self.user_repository.update(user)
    
    def delete_user(self, user_id: int) -> bool:
        """
        Remove um usuário.
        
        Args:
            user_id: ID do usuário
        
        Returns:
            bool: True se removido com sucesso, False caso contrário
        """
        if user_id <= 0:
            return False
        
        return self.user_repository.delete(user_id)
    
    def activate_user(self, user_id: int) -> Optional[User]:
        """
        Ativa um usuário.
        
        Args:
            user_id: ID do usuário
        
        Returns:
            Optional[User]: Usuário ativado ou None se não encontrado
        """
        user = self.user_repository.get_by_id(user_id)
        if not user:
            return None
        
        user.activate()
        return self.user_repository.update(user)
    
    def suspend_user(self, user_id: int) -> Optional[User]:
        """
        Suspende um usuário.
        
        Args:
            user_id: ID do usuário
        
        Returns:
            Optional[User]: Usuário suspenso ou None se não encontrado
        """
        user = self.user_repository.get_by_id(user_id)
        if not user:
            return None
        
        user.suspend()
        return self.user_repository.update(user)