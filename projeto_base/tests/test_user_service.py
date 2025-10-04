"""
TESTES PARA USER SERVICE
========================

Testes unitários para o serviço de usuários,
seguindo boas práticas de TDD.
"""

import pytest
from unittest.mock import Mock

from src.core.user_service import UserService
from src.domain.user_entity import (
    User, CreateUserRequest, UpdateUserRequest,
    UserRole, UserStatus
)


class TestUserService:
    """Classe de testes para UserService"""
    
    def setup_method(self):
        """Setup executado antes de cada teste"""
        self.mock_repository = Mock()
        self.user_service = UserService(self.mock_repository)
    
    def test_create_user_success(self):
        """Teste de criação de usuário com sucesso"""
        # Arrange
        request = CreateUserRequest(
            name="João Silva",
            email="joao@email.com",
            password="senha123456"
        )
        
        expected_user = User(
            id=1,
            name="João Silva",
            email="joao@email.com",
            password_hash="hash_da_senha",
            role=UserRole.USER,
            status=UserStatus.ACTIVE
        )
        
        self.mock_repository.get_by_email.return_value = None
        self.mock_repository.create.return_value = expected_user
        
        # Act
        result = self.user_service.create_user(request)
        
        # Assert
        assert result.name == "João Silva"
        assert result.email == "joao@email.com"
        assert result.role == UserRole.USER
        self.mock_repository.create.assert_called_once()
    
    def test_create_user_invalid_data(self):
        """Teste de criação de usuário com dados inválidos"""
        # Arrange
        request = CreateUserRequest(
            name="",  # Nome inválido
            email="email_invalido",  # Email inválido
            password="123"  # Senha muito curta
        )
        
        # Act & Assert
        with pytest.raises(ValueError):
            self.user_service.create_user(request)
    
    def test_create_user_duplicate_email(self):
        """Teste de criação de usuário com email duplicado"""
        # Arrange
        request = CreateUserRequest(
            name="João Silva",
            email="joao@email.com",
            password="senha123456"
        )
        
        existing_user = User(
            id=1,
            name="Outro João",
            email="joao@email.com",
            password_hash="hash",
            role=UserRole.USER,
            status=UserStatus.ACTIVE
        )
        
        self.mock_repository.get_by_email.return_value = existing_user
        
        # Act & Assert
        with pytest.raises(ValueError, match="já está em uso"):
            self.user_service.create_user(request)
    
    def test_get_user_by_id_success(self):
        """Teste de busca de usuário por ID com sucesso"""
        # Arrange
        user_id = 1
        expected_user = User(
            id=1,
            name="João Silva",
            email="joao@email.com",
            password_hash="hash",
            role=UserRole.USER,
            status=UserStatus.ACTIVE
        )
        
        self.mock_repository.get_by_id.return_value = expected_user
        
        # Act
        result = self.user_service.get_user_by_id(user_id)
        
        # Assert
        assert result == expected_user
        self.mock_repository.get_by_id.assert_called_once_with(user_id)
    
    def test_get_user_by_id_not_found(self):
        """Teste de busca de usuário por ID não encontrado"""
        # Arrange
        user_id = 999
        self.mock_repository.get_by_id.return_value = None
        
        # Act
        result = self.user_service.get_user_by_id(user_id)
        
        # Assert
        assert result is None
    
    def test_get_user_by_id_invalid_id(self):
        """Teste de busca de usuário com ID inválido"""
        # Arrange
        invalid_ids = [0, -1, -999]
        
        for user_id in invalid_ids:
            # Act
            result = self.user_service.get_user_by_id(user_id)
            
            # Assert
            assert result is None
            
        # Repositório não deve ser chamado para IDs inválidos
        self.mock_repository.get_by_id.assert_not_called()


if __name__ == "__main__":
    pytest.main([__file__])