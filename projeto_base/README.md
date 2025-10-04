# PROJETO BASE PYTHON

Um template escalável para projetos Python seguindo **Clean Architecture** e princípios **SOLID**.

## 🚀 Stack Tecnológica

- **FastAPI** - Framework web moderno e rápido
- **SQLAlchemy** - ORM para banco de dados
- **Pydantic** - Validação de dados e tipagem
- **Pytest** - Framework de testes
- **Black** - Formatador de código
- **Mypy** - Verificador de tipos estáticos

## 📁 Estrutura do Projeto

```
projeto_base/
├── src/
│   ├── core/                  # Lógica de negócio
│   │   ├── config.py         # Configurações centralizadas
│   │   └── user_service.py   # Serviços de usuário
│   ├── domain/               # Entidades de domínio
│   │   └── user_entity.py    # Entidade User
│   ├── infrastructure/       # Camada de infraestrutura
│   │   ├── database.py       # Configuração do banco
│   │   └── user_repository.py # Repositório de usuários
│   └── presentation/         # Camada de apresentação
│       └── routes/           # Rotas/endpoints
│           ├── user_routes.py
│           └── auth_routes.py
├── tests/                    # Testes automatizados
├── main.py                   # Ponto de entrada da aplicação
├── requirements.txt          # Dependências
└── .env                      # Variáveis de ambiente
```

## 🏗️ Arquitetura

### Clean Architecture

- **Domain**: Entidades e regras de negócio
- **Core**: Casos de uso e lógica de aplicação
- **Infrastructure**: Banco de dados, APIs externas
- **Presentation**: Controllers, rotas, serialização

### Princípios SOLID Aplicados

1. **SRP** - Cada classe tem uma responsabilidade única
2. **OCP** - Aberto para extensão, fechado para modificação
3. **LSP** - Substituição de Liskov respeitada
4. **ISP** - Interfaces segregadas e específicas
5. **DIP** - Dependência de abstrações, não implementações

## 🛠️ Como Executar

### 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 2. Configurar Ambiente

```bash
cp .env.example .env
# Edite as variáveis conforme necessário
```

### 3. Executar Aplicação

```bash
python main.py
```

### 4. Acessar Documentação

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🧪 Testes

```bash
# Executar todos os testes
pytest

# Executar com coverage
pytest --cov=src

# Executar testes específicos
pytest tests/test_user_service.py
```

## 🎨 Formatação e Linting

```bash
# Formatação automática
black .

# Verificação de estilo
flake8

# Verificação de tipos
mypy src/
```

## 📡 Endpoints Disponíveis

### Usuários

- `POST /api/v1/users/` - Criar usuário
- `GET /api/v1/users/{id}` - Buscar usuário
- `GET /api/v1/users/` - Listar usuários
- `PUT /api/v1/users/{id}` - Atualizar usuário
- `DELETE /api/v1/users/{id}` - Deletar usuário

### Autenticação

- `POST /api/v1/auth/login` - Login
- `POST /api/v1/auth/logout` - Logout
- `POST /api/v1/auth/refresh` - Renovar token

## 🔧 Configurações

As configurações são gerenciadas pelo arquivo `src/core/config.py` e podem ser sobrescritas por variáveis de ambiente ou arquivo `.env`.

### Variáveis Principais

- `DATABASE_URL` - URL do banco de dados
- `SECRET_KEY` - Chave secreta para JWT
- `ENVIRONMENT` - Ambiente (development/production/test)

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT.
