"""
DOCUMENTAÇÃO PYTHON - ESSENCIAL PARA DESENVOLVEDOR EXPERIENTE
=============================================================

Autor: GitHub Copilot
Data: Outubro 2025
Público: Desenvolvedor com experiência em JS/TS/React/Vue/Laravel

ÍNDICE:
1. Sintaxe Básica vs JavaScript
2. Tipagem Estática (Type Hints)
3. Estruturas de Dados
4. Classes e OOP
5. Princípios SOLID
6. Gerenciamento de Dependências
7. Frameworks Principais
8. Patterns Comuns
"""

# =============================================================================
# 1. SINTAXE BÁSICA - COMPARAÇÃO COM JAVASCRIPT
# =============================================================================

# VARIÁVEIS E TIPOS
# JavaScript: const name = "João"; let age = 25;
# Python:
name: str = "João"
age: int = 25
is_active: bool = True
price: float = 99.99

# ARRAYS/LISTAS
# JavaScript: const items = [1, 2, 3];
# Python:
items: list[int] = [1, 2, 3]
mixed_list: list = [1, "texto", True]

# OBJETOS/DICIONÁRIOS
# JavaScript: const user = { name: "João", age: 25 };
# Python:
user: dict[str, any] = {"name": "João", "age": 25}

# FUNÇÕES
# JavaScript: const sum = (a, b) => a + b;
# Python:
def sum_numbers(a: int, b: int) -> int:
    return a + b

# ARROW FUNCTIONS EQUIVALENTE
add = lambda a, b: a + b

# =============================================================================
# 2. TIPAGEM ESTÁTICA - TYPE HINTS (similar ao TypeScript)
# =============================================================================

from typing import Optional, Union, List, Dict, Tuple, Callable
from dataclasses import dataclass
from enum import Enum

# TIPOS OPCIONAIS
def get_user(id: int) -> Optional[dict]:
    """Retorna user ou None - similar ao Type | null do TS"""
    return {"id": id, "name": "João"} if id > 0 else None

# UNION TYPES
def process_data(data: Union[str, int, dict]) -> str:
    """Aceita múltiplos tipos - similar ao union types do TS"""
    return str(data)

# GENERIC TYPES
from typing import TypeVar, Generic
T = TypeVar('T')

class Repository(Generic[T]):
    def __init__(self) -> None:
        self.items: List[T] = []
    
    def add(self, item: T) -> None:
        self.items.append(item)
    
    def get_all(self) -> List[T]:
        return self.items

# =============================================================================
# 3. DATACLASSES - EQUIVALENTE AOS INTERFACES/TYPES DO TS
# =============================================================================

@dataclass
class User:
    """Equivale a uma interface TypeScript com implementação automática"""
    id: int
    name: str
    email: str
    is_active: bool = True
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "is_active": self.is_active
        }

# ENUMS
class UserRole(Enum):
    ADMIN = "admin"
    USER = "user"
    MODERATOR = "moderator"

# =============================================================================
# 4. CLASSES E OOP - PRINCÍPIOS SOLID
# =============================================================================

from abc import ABC, abstractmethod

# SINGLE RESPONSIBILITY PRINCIPLE (SRP)
class UserValidator:
    """Responsabilidade única: validar dados de usuário"""
    
    @staticmethod
    def validate_email(email: str) -> bool:
        return "@" in email and "." in email
    
    @staticmethod
    def validate_password(password: str) -> bool:
        return len(password) >= 8

class UserRepository:
    """Responsabilidade única: persistência de dados"""
    
    def __init__(self):
        self.users: List[User] = []
    
    def save(self, user: User) -> bool:
        self.users.append(user)
        return True
    
    def find_by_id(self, user_id: int) -> Optional[User]:
        return next((u for u in self.users if u.id == user_id), None)

# OPEN/CLOSED PRINCIPLE (OCP)
class NotificationSender(ABC):
    """Aberto para extensão, fechado para modificação"""
    
    @abstractmethod
    def send(self, message: str, recipient: str) -> bool:
        pass

class EmailSender(NotificationSender):
    def send(self, message: str, recipient: str) -> bool:
        print(f"Enviando email para {recipient}: {message}")
        return True

class SMSSender(NotificationSender):
    def send(self, message: str, recipient: str) -> bool:
        print(f"Enviando SMS para {recipient}: {message}")
        return True

# LISKOV SUBSTITUTION PRINCIPLE (LSP)
class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass

class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height
    
    def area(self) -> float:
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius
    
    def area(self) -> float:
        return 3.14159 * self.radius ** 2

# INTERFACE SEGREGATION PRINCIPLE (ISP)
class Readable(ABC):
    @abstractmethod
    def read(self) -> str:
        pass

class Writable(ABC):
    @abstractmethod
    def write(self, data: str) -> bool:
        pass

class FileManager(Readable, Writable):
    def read(self) -> str:
        return "file content"
    
    def write(self, data: str) -> bool:
        print(f"Writing: {data}")
        return True

# DEPENDENCY INVERSION PRINCIPLE (DIP)
class UserService:
    """Depende de abstrações, não de implementações concretas"""
    
    def __init__(self, 
                 repository: UserRepository, 
                 validator: UserValidator,
                 notifier: NotificationSender):
        self.repository = repository
        self.validator = validator
        self.notifier = notifier
    
    def create_user(self, name: str, email: str, password: str) -> Optional[User]:
        # Validação
        if not self.validator.validate_email(email):
            return None
        if not self.validator.validate_password(password):
            return None
        
        # Criação
        user = User(id=1, name=name, email=email)
        
        # Persistência
        if self.repository.save(user):
            # Notificação
            self.notifier.send("Bem-vindo!", email)
            return user
        
        return None

# =============================================================================
# 5. DECORATORS - SIMILAR AOS DECORATORS DO TS
# =============================================================================

from functools import wraps
import time

def timing_decorator(func: Callable) -> Callable:
    """Mede tempo de execução - similar aos decorators do TS"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} executou em {end - start:.4f}s")
        return result
    return wrapper

def cache_decorator(func: Callable) -> Callable:
    """Cache simples"""
    cache = {}
    
    @wraps(func)
    def wrapper(*args):
        if args in cache:
            return cache[args]
        result = func(*args)
        cache[args] = result
        return result
    return wrapper

# Uso dos decorators
@timing_decorator
@cache_decorator
def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# =============================================================================
# 6. CONTEXT MANAGERS - EQUIVALENTE AO try/finally AUTOMÁTICO
# =============================================================================

from contextlib import contextmanager

class DatabaseConnection:
    def __enter__(self):
        print("Conectando ao banco...")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Fechando conexão...")
    
    def query(self, sql: str) -> list:
        return [{"id": 1, "name": "teste"}]

# Uso do context manager
def example_database_usage():
    with DatabaseConnection() as db:
        results = db.query("SELECT * FROM users")
        return results
    # Conexão é automaticamente fechada

# =============================================================================
# 7. ASYNC/AWAIT - SIMILAR AO JAVASCRIPT
# =============================================================================

import asyncio
from typing import Any

async def fetch_user_data(user_id: int) -> dict:
    """Simula uma chamada async para API"""
    await asyncio.sleep(1)  # Simula delay
    return {"id": user_id, "name": f"User {user_id}"}

async def fetch_multiple_users(user_ids: List[int]) -> List[dict]:
    """Executa múltiplas chamadas async em paralelo"""
    tasks = [fetch_user_data(uid) for uid in user_ids]
    return await asyncio.gather(*tasks)

# =============================================================================
# 8. ERROR HANDLING - SIMILAR AO TRY/CATCH
# =============================================================================

class UserNotFoundError(Exception):
    """Custom exception"""
    pass

def safe_user_operation(user_id: int) -> Optional[dict]:
    try:
        if user_id <= 0:
            raise UserNotFoundError(f"User {user_id} not found")
        
        return {"id": user_id, "name": "João"}
    
    except UserNotFoundError as e:
        print(f"Erro específico: {e}")
        return None
    
    except Exception as e:
        print(f"Erro geral: {e}")
        return None
    
    finally:
        print("Operação finalizada")

# =============================================================================
# 9. PATTERNS COMUNS
# =============================================================================

# FACTORY PATTERN
class UserFactory:
    @staticmethod
    def create_admin(name: str, email: str) -> User:
        return User(id=1, name=name, email=email, is_active=True)
    
    @staticmethod
    def create_regular_user(name: str, email: str) -> User:
        return User(id=2, name=name, email=email, is_active=False)

# SINGLETON PATTERN
class DatabaseManager:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

# OBSERVER PATTERN
class EventEmitter:
    def __init__(self):
        self.listeners: Dict[str, List[Callable]] = {}
    
    def on(self, event: str, callback: Callable) -> None:
        if event not in self.listeners:
            self.listeners[event] = []
        self.listeners[event].append(callback)
    
    def emit(self, event: str, data: Any = None) -> None:
        if event in self.listeners:
            for callback in self.listeners[event]:
                callback(data)

# =============================================================================
# 10. EXEMPLO DE USO COMPLETO
# =============================================================================

def main_example():
    """Exemplo de uso seguindo boas práticas"""
    
    # Injeção de dependência
    repository = UserRepository()
    validator = UserValidator()
    email_sender = EmailSender()
    
    user_service = UserService(repository, validator, email_sender)
    
    # Criação de usuário
    user = user_service.create_user(
        name="João Silva",
        email="joao@email.com",
        password="senha123456"
    )
    
    if user:
        print(f"Usuário criado: {user.to_dict()}")
    else:
        print("Falha ao criar usuário")

# Execução assíncrona
async def async_example():
    user_ids = [1, 2, 3, 4, 5]
    users = await fetch_multiple_users(user_ids)
    print(f"Carregados {len(users)} usuários")

if __name__ == "__main__":
    # Execução síncrona
    main_example()
    
    # Execução assíncrona
    # asyncio.run(async_example())

"""
PRINCIPAIS DIFERENÇAS DO JAVASCRIPT:
===================================

1. INDENTAÇÃO: Python usa indentação em vez de {}
2. TIPAGEM: Type hints são opcionais mas recomendados
3. CLASSES: Mais verbosas que JS, mas mais estruturadas
4. IMPORTS: Sistema de módulos mais robusto
5. ASYNC: Sintaxe similar, mas com asyncio
6. DECORATORS: Similar aos decorators do TS
7. CONTEXT MANAGERS: Recurso único do Python para gerenciamento de recursos

FRAMEWORKS PRINCIPAIS:
=====================

WEB: FastAPI (similar Express), Django (similar Laravel)
DATA: Pandas, NumPy
ML: TensorFlow, PyTorch
TESTING: pytest
ORM: SQLAlchemy (similar Eloquent)
"""