"""
ROUTES DE USUÁRIOS
==================

Este módulo define as rotas/endpoints relacionadas a usuários,
seguindo o padrão de separação de responsabilidades.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from src.infrastructure.database import get_db
from src.domain.user_entity import User, CreateUserRequest, UpdateUserRequest
from src.core.user_service import UserService
from src.infrastructure.user_repository import UserRepository

router = APIRouter()


def get_user_service(db: Session = Depends(get_db)) -> UserService:
    """Dependency injection para UserService"""
    repository = UserRepository(db)
    return UserService(repository)


@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_user(
    request: CreateUserRequest,
    user_service: UserService = Depends(get_user_service)
):
    """
    Cria um novo usuário.
    
    Args:
        request: Dados do usuário a ser criado
        user_service: Serviço de usuários (injetado)
    
    Returns:
        dict: Dados do usuário criado
    
    Raises:
        HTTPException: Se houver erro na criação
    """
    try:
        user = user_service.create_user(request)
        return {
            "message": "Usuário criado com sucesso",
            "user": user.to_dict()
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno do servidor"
        )


@router.get("/{user_id}", response_model=dict)
async def get_user(
    user_id: int,
    user_service: UserService = Depends(get_user_service)
):
    """
    Busca um usuário por ID.
    
    Args:
        user_id: ID do usuário
        user_service: Serviço de usuários (injetado)
    
    Returns:
        dict: Dados do usuário
    
    Raises:
        HTTPException: Se o usuário não for encontrado
    """
    user = user_service.get_user_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado"
        )
    
    return {
        "user": user.to_dict()
    }


@router.get("/", response_model=dict)
async def list_users(
    skip: int = 0,
    limit: int = 100,
    user_service: UserService = Depends(get_user_service)
):
    """
    Lista usuários com paginação.
    
    Args:
        skip: Número de registros para pular
        limit: Número máximo de registros a retornar
        user_service: Serviço de usuários (injetado)
    
    Returns:
        dict: Lista de usuários
    """
    users = user_service.list_users(skip=skip, limit=limit)
    return {
        "users": [user.to_dict() for user in users],
        "total": len(users),
        "skip": skip,
        "limit": limit
    }


@router.put("/{user_id}", response_model=dict)
async def update_user(
    user_id: int,
    request: UpdateUserRequest,
    user_service: UserService = Depends(get_user_service)
):
    """
    Atualiza um usuário.
    
    Args:
        user_id: ID do usuário
        request: Dados para atualização
        user_service: Serviço de usuários (injetado)
    
    Returns:
        dict: Dados do usuário atualizado
    
    Raises:
        HTTPException: Se houver erro na atualização
    """
    try:
        user = user_service.update_user(user_id, request)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuário não encontrado"
            )
        
        return {
            "message": "Usuário atualizado com sucesso",
            "user": user.to_dict()
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    user_service: UserService = Depends(get_user_service)
):
    """
    Remove um usuário.
    
    Args:
        user_id: ID do usuário
        user_service: Serviço de usuários (injetado)
    
    Raises:
        HTTPException: Se o usuário não for encontrado
    """
    success = user_service.delete_user(user_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado"
        )