"""
ROUTES DE AUTENTICAÇÃO
======================

Este módulo define as rotas/endpoints relacionadas à autenticação.
"""

from fastapi import APIRouter

router = APIRouter()


@router.post("/login")
async def login():
    """Endpoint para login de usuários"""
    return {"message": "Login endpoint - a implementar"}


@router.post("/logout")
async def logout():
    """Endpoint para logout de usuários"""
    return {"message": "Logout endpoint - a implementar"}


@router.post("/refresh")
async def refresh_token():
    """Endpoint para renovar token"""
    return {"message": "Refresh token endpoint - a implementar"}