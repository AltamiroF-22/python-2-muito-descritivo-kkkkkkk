"""
CONFIGURAÇÕES CENTRALIZADAS DO PROJETO
======================================

Este arquivo centraliza todas as configurações da aplicação,
seguindo o princípio de Single Responsibility (SRP).
"""

from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """
    Configurações da aplicação usando Pydantic Settings.
    Permite carregar configurações de variáveis de ambiente,
    arquivos .env e valores padrão.
    """
    
    # Configurações da aplicação
    app_name: str = "Projeto Base Python"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # Configurações do banco de dados
    database_url: str = "sqlite:///./projeto_base.db"
    database_echo: bool = False
    
    # Configurações de segurança
    secret_key: str = "sua-chave-secreta-super-segura-aqui"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # Configurações do servidor
    host: str = "0.0.0.0"
    port: int = 8000
    
    # Configurações de CORS
    cors_origins: list[str] = ["*"]
    
    # Configurações de logging
    log_level: str = "INFO"
    log_format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    class Config:
        """Configuração do Pydantic Settings"""
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Instância global das configurações
settings = Settings()


# Configurações específicas por ambiente
class DevelopmentSettings(Settings):
    """Configurações para ambiente de desenvolvimento"""
    debug: bool = True
    database_echo: bool = True
    log_level: str = "DEBUG"


class ProductionSettings(Settings):
    """Configurações para ambiente de produção"""
    debug: bool = False
    database_echo: bool = False
    log_level: str = "WARNING"
    cors_origins: list[str] = [
        "https://meudominio.com",
        "https://www.meudominio.com"
    ]


class TestSettings(Settings):
    """Configurações para ambiente de testes"""
    database_url: str = "sqlite:///./test.db"
    debug: bool = True


def get_settings() -> Settings:
    """
    Factory function para obter as configurações baseadas no ambiente.
    
    Returns:
        Settings: Configurações apropriadas para o ambiente atual
    """
    environment = os.getenv("ENVIRONMENT", "development").lower()
    
    if environment == "production":
        return ProductionSettings()
    elif environment == "test":
        return TestSettings()
    else:
        return DevelopmentSettings()