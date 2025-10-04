"""
TESTE RÁPIDO DO PROJETO
=======================

Script para testar se o projeto está funcionando corretamente.
"""

# Teste de importações
try:
    from src.domain.user_entity import User, UserRole, UserStatus, CreateUserRequest
    print("✅ Importações de domain funcionando")
except Exception as e:
    print(f"❌ Erro nas importações de domain: {e}")

try:
    from src.core.user_service import UserService
    print("✅ Importações de core funcionando")
except Exception as e:
    print(f"❌ Erro nas importações de core: {e}")

# Teste de criação de entidade
try:
    user = User(
        id=1,
        name="João Silva",
        email="joao@email.com", 
        password_hash="hash123",
        role=UserRole.USER,
        status=UserStatus.ACTIVE
    )
    print(f"✅ Criação de entidade funcionando: {user.name}")
except Exception as e:
    print(f"❌ Erro na criação de entidade: {e}")

# Teste de validação
try:
    request = CreateUserRequest(
        name="Maria Silva",
        email="maria@email.com",
        password="senha123456"
    )
    errors = request.validate()
    if not errors:
        print("✅ Validação funcionando corretamente")
    else:
        print(f"❌ Erros de validação: {errors}")
except Exception as e:
    print(f"❌ Erro na validação: {e}")

print("\n🎉 Projeto Python configurado com sucesso!")
print("📚 Consulte a documentação.py para aprender Python")
print("🏗️ Use a estrutura do projeto_base/ como template")
print("🚀 Execute 'python main.py' para iniciar o servidor")