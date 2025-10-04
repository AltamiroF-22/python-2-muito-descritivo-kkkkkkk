"""
SERVIÇO DE APLICAÇÃO DESKTOP
=============================

Centraliza a lógica de negócio da aplicação desktop.
Implementa o padrão Application Service do DDD.
"""

from typing import List, Optional, Dict, Any
import threading
import time
from datetime import datetime


class ApplicationService:
    """
    Serviço central da aplicação desktop.
    
    Responsabilidades:
    - Coordenar operações entre camadas
    - Implementar casos de uso da aplicação
    - Gerenciar transações
    - Aplicar regras de negócio
    """
    
    def __init__(self, database):
        """
        Inicializa o serviço com dependências.
        
        Args:
            database: Instância do banco de dados local
        """
        self.database = database
        self.is_running = True
        
        # Cache para melhor performance
        self._user_cache: Dict[int, Dict] = {}
        self._cache_timestamp = None
        
        print("✅ ApplicationService inicializado")
    
    # =================================================================
    # OPERAÇÕES DE USUÁRIOS
    # =================================================================
    
    def create_user(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Cria um novo usuário no sistema.
        
        Args:
            user_data: Dados do usuário a ser criado
            
        Returns:
            Dict com dados do usuário criado
            
        Raises:
            ValueError: Se dados são inválidos
        """
        
        # Validação de entrada
        self._validate_user_data(user_data)
        
        # Verifica email único
        if self._email_exists(user_data.get('email')):
            raise ValueError(f"Email {user_data.get('email')} já está em uso")
        
        # Prepara dados para persistência
        user_record = {
            'name': user_data['name'].strip(),
            'email': user_data['email'].lower().strip(),
            'password_hash': self._hash_password(user_data.get('password', '')),
            'role': user_data.get('role', 'USER'),
            'status': user_data.get('status', 'ACTIVE'),
            'created_at': datetime.now(),
            'updated_at': datetime.now()
        }
        
        # Persiste no banco
        user_id = self.database.create_user(user_record)
        user_record['id'] = user_id
        
        # Atualiza cache
        self._invalidate_cache()
        
        return user_record
    
    def get_user_by_id(self, user_id: int) -> Optional[Dict[str, Any]]:
        """
        Busca usuário por ID.
        
        Args:
            user_id: ID do usuário
            
        Returns:
            Dados do usuário ou None se não encontrado
        """
        
        if user_id <= 0:
            return None
        
        # Verifica cache primeiro
        if self._is_cache_valid() and user_id in self._user_cache:
            return self._user_cache[user_id]
        
        # Busca no banco
        user = self.database.get_user_by_id(user_id)
        
        # Atualiza cache
        if user:
            self._user_cache[user_id] = user
        
        return user
    
    def list_users(self, filters: Optional[Dict] = None) -> List[Dict[str, Any]]:
        """
        Lista usuários com filtros opcionais.
        
        Args:
            filters: Filtros a serem aplicados (opcional)
            
        Returns:
            Lista de usuários
        """
        
        # Verifica cache
        if self._is_cache_valid():
            users = list(self._user_cache.values())
        else:
            users = self.database.list_users()
            
            # Atualiza cache
            self._user_cache = {user['id']: user for user in users}
            self._cache_timestamp = time.time()
        
        # Aplica filtros se fornecidos
        if filters:
            users = self._apply_user_filters(users, filters)
        
        return users
    
    def update_user(self, user_id: int, user_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Atualiza dados de um usuário.
        
        Args:
            user_id: ID do usuário
            user_data: Novos dados do usuário
            
        Returns:
            Dados atualizados ou None se não encontrado
        """
        
        # Verifica se usuário existe
        existing_user = self.get_user_by_id(user_id)
        if not existing_user:
            return None
        
        # Valida dados parciais
        self._validate_user_data(user_data, partial=True)
        
        # Verifica email único (se alterado)
        new_email = user_data.get('email')
        if new_email and new_email != existing_user['email']:
            if self._email_exists(new_email, exclude_id=user_id):
                raise ValueError(f"Email {new_email} já está em uso")
        
        # Prepara dados para atualização
        update_data = {}
        for field in ['name', 'email', 'role', 'status']:
            if field in user_data:
                update_data[field] = user_data[field]
        
        if update_data:
            update_data['updated_at'] = datetime.now()
            
            # Atualiza no banco
            updated_user = self.database.update_user(user_id, update_data)
            
            # Atualiza cache
            if updated_user:
                self._user_cache[user_id] = updated_user
            
            return updated_user
        
        return existing_user
    
    def delete_user(self, user_id: int) -> bool:
        """
        Remove um usuário do sistema.
        
        Args:
            user_id: ID do usuário
            
        Returns:
            True se removido com sucesso
        """
        
        if user_id <= 0:
            return False
        
        # Verifica se usuário existe
        if not self.get_user_by_id(user_id):
            return False
        
        # Remove do banco
        success = self.database.delete_user(user_id)
        
        # Remove do cache
        if success and user_id in self._user_cache:
            del self._user_cache[user_id]
        
        return success
    
    # =================================================================
    # OPERAÇÕES DE PROCESSAMENTO ASSÍNCRONO
    # =================================================================
    
    def start_background_task(self, task_name: str, task_params: Dict) -> str:
        """
        Inicia uma tarefa em background.
        
        Args:
            task_name: Nome da tarefa
            task_params: Parâmetros da tarefa
            
        Returns:
            ID da tarefa iniciada
        """
        
        task_id = f"TASK_{int(time.time() * 1000)}"
        
        # Inicia tarefa em thread separada
        task_thread = threading.Thread(
            target=self._execute_background_task,
            args=(task_id, task_name, task_params),
            daemon=True
        )
        task_thread.start()
        
        return task_id
    
    def _execute_background_task(self, task_id: str, task_name: str, params: Dict) -> None:
        """
        Executa tarefa em background.
        
        Args:
            task_id: ID da tarefa
            task_name: Nome da tarefa
            params: Parâmetros da tarefa
        """
        
        try:
            print(f"🚀 Iniciando tarefa {task_id}: {task_name}")
            
            # Simula diferentes tipos de tarefas
            if task_name == "data_processing":
                self._process_data_task(task_id, params)
            elif task_name == "report_generation":
                self._generate_report_task(task_id, params)
            elif task_name == "database_cleanup":
                self._cleanup_database_task(task_id, params)
            else:
                self._generic_task(task_id, params)
            
            print(f"✅ Tarefa {task_id} concluída com sucesso")
            
        except Exception as e:
            print(f"❌ Erro na tarefa {task_id}: {str(e)}")
    
    def _process_data_task(self, task_id: str, params: Dict) -> None:
        """Simula processamento de dados"""
        
        total_items = params.get('items', 100)
        
        for i in range(total_items):
            if not self.is_running:
                break
            
            # Simula processamento
            time.sleep(0.01)
            
            # Simula progresso
            progress = (i + 1) / total_items * 100
            if i % 10 == 0:  # Log a cada 10%
                print(f"📊 Tarefa {task_id}: {progress:.1f}% concluído")
    
    def _generate_report_task(self, task_id: str, params: Dict) -> None:
        """Simula geração de relatório"""
        
        report_type = params.get('type', 'users')
        
        print(f"📄 Gerando relatório do tipo: {report_type}")
        
        # Simula coleta de dados
        time.sleep(0.5)
        print(f"📊 Coletando dados para {task_id}...")
        
        # Simula processamento
        time.sleep(1.0)
        print(f"⚙️ Processando dados para {task_id}...")
        
        # Simula geração
        time.sleep(0.5)
        print(f"📄 Gerando arquivo para {task_id}...")
    
    def _cleanup_database_task(self, task_id: str, params: Dict) -> None:
        """Simula limpeza do banco de dados"""
        
        print(f"🧹 Iniciando limpeza do banco para {task_id}")
        
        # Simula diferentes etapas de limpeza
        cleanup_steps = [
            "Limpando logs antigos",
            "Removendo dados temporários", 
            "Otimizando índices",
            "Compactando tabelas"
        ]
        
        for step in cleanup_steps:
            if not self.is_running:
                break
                
            print(f"🧹 {task_id}: {step}")
            time.sleep(0.3)
    
    def _generic_task(self, task_id: str, params: Dict) -> None:
        """Tarefa genérica"""
        
        duration = params.get('duration', 2.0)
        steps = params.get('steps', 5)
        
        step_duration = duration / steps
        
        for i in range(steps):
            if not self.is_running:
                break
                
            time.sleep(step_duration)
            progress = (i + 1) / steps * 100
            print(f"⚙️ Tarefa {task_id}: Passo {i+1}/{steps} ({progress:.1f}%)")
    
    # =================================================================
    # MÉTODOS DE RELATÓRIOS E ESTATÍSTICAS
    # =================================================================
    
    def get_dashboard_stats(self) -> Dict[str, Any]:
        """
        Obtém estatísticas para o dashboard.
        
        Returns:
            Dicionário com estatísticas
        """
        
        users = self.list_users()
        
        stats = {
            'total_users': len(users),
            'active_users': len([u for u in users if u.get('status') == 'ACTIVE']),
            'inactive_users': len([u for u in users if u.get('status') == 'INACTIVE']),
            'admin_users': len([u for u in users if u.get('role') == 'ADMIN']),
            'last_update': datetime.now().isoformat()
        }
        
        return stats
    
    def generate_user_report(self) -> Dict[str, Any]:
        """
        Gera relatório completo de usuários.
        
        Returns:
            Relatório estruturado
        """
        
        users = self.list_users()
        stats = self.get_dashboard_stats()
        
        report = {
            'title': 'Relatório de Usuários',
            'generated_at': datetime.now().isoformat(),
            'summary': stats,
            'users': users,
            'total_pages': (len(users) // 50) + 1,  # 50 usuários por página
        }
        
        return report
    
    # =================================================================
    # MÉTODOS PRIVADOS E UTILITÁRIOS
    # =================================================================
    
    def _validate_user_data(self, user_data: Dict[str, Any], partial: bool = False) -> None:
        """
        Valida dados de usuário.
        
        Args:
            user_data: Dados a serem validados
            partial: Se True, valida apenas campos presentes
        """
        
        errors = []
        
        # Validação de nome
        if 'name' in user_data or not partial:
            name = user_data.get('name', '').strip()
            if not name or len(name) < 2:
                errors.append("Nome deve ter pelo menos 2 caracteres")
        
        # Validação de email
        if 'email' in user_data or not partial:
            email = user_data.get('email', '').strip()
            if not email or '@' not in email or '.' not in email:
                errors.append("Email inválido")
        
        # Validação de senha (apenas para criação)
        if not partial and 'password' in user_data:
            password = user_data.get('password', '')
            if len(password) < 8:
                errors.append("Senha deve ter pelo menos 8 caracteres")
        
        # Validação de role
        if 'role' in user_data:
            role = user_data.get('role')
            if role not in ['USER', 'ADMIN', 'MODERATOR']:
                errors.append("Role inválido")
        
        # Validação de status
        if 'status' in user_data:
            status = user_data.get('status')
            if status not in ['ACTIVE', 'INACTIVE', 'SUSPENDED']:
                errors.append("Status inválido")
        
        if errors:
            raise ValueError(f"Dados inválidos: {', '.join(errors)}")
    
    def _email_exists(self, email: str, exclude_id: Optional[int] = None) -> bool:
        """
        Verifica se email já existe no sistema.
        
        Args:
            email: Email a ser verificado
            exclude_id: ID a ser excluído da verificação
            
        Returns:
            True se email já existe
        """
        
        users = self.list_users()
        for user in users:
            if user['email'].lower() == email.lower():
                if exclude_id is None or user['id'] != exclude_id:
                    return True
        
        return False
    
    def _hash_password(self, password: str) -> str:
        """
        Gera hash da senha.
        
        Args:
            password: Senha em texto puro
            
        Returns:
            Hash da senha
        """
        
        import hashlib
        return hashlib.sha256(password.encode()).hexdigest()
    
    def _apply_user_filters(self, users: List[Dict], filters: Dict) -> List[Dict]:
        """
        Aplica filtros à lista de usuários.
        
        Args:
            users: Lista de usuários
            filters: Filtros a serem aplicados
            
        Returns:
            Lista filtrada
        """
        
        filtered_users = users
        
        # Filtro por status
        if 'status' in filters:
            status = filters['status']
            filtered_users = [u for u in filtered_users if u.get('status') == status]
        
        # Filtro por role
        if 'role' in filters:
            role = filters['role']
            filtered_users = [u for u in filtered_users if u.get('role') == role]
        
        # Filtro por texto (nome ou email)
        if 'search' in filters:
            search = filters['search'].lower()
            filtered_users = [
                u for u in filtered_users 
                if search in u.get('name', '').lower() or search in u.get('email', '').lower()
            ]
        
        return filtered_users
    
    def _is_cache_valid(self) -> bool:
        """Verifica se o cache ainda é válido"""
        
        if self._cache_timestamp is None:
            return False
        
        # Cache válido por 30 segundos
        return (time.time() - self._cache_timestamp) < 30
    
    def _invalidate_cache(self) -> None:
        """Invalida o cache"""
        
        self._user_cache.clear()
        self._cache_timestamp = None
    
    def shutdown(self) -> None:
        """Finaliza o serviço"""
        
        self.is_running = False
        print("🛑 ApplicationService finalizado")