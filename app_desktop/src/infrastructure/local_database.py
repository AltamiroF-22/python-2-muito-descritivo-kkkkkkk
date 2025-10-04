"""
BANCO DE DADOS LOCAL
====================

Implementação de banco de dados local usando SQLite.
Padrão Repository para persistência de dados.
"""

import sqlite3
import os
from typing import List, Dict, Any, Optional
from datetime import datetime
import threading


class LocalDatabase:
    """
    Banco de dados local usando SQLite.
    
    Implementa operações CRUD para a aplicação desktop.
    Thread-safe para uso em aplicações multi-threaded.
    """
    
    def __init__(self, db_path: str):
        """
        Inicializa conexão com banco de dados.
        
        Args:
            db_path: Caminho para o arquivo do banco
        """
        self.db_path = db_path
        self.lock = threading.Lock()
        
        # Cria diretório se não existir
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        # Inicializa banco
        self._initialize_database()
        
        print(f"✅ Banco de dados inicializado: {db_path}")
    
    def _initialize_database(self) -> None:
        """Cria tabelas se não existirem"""
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row  # Permite acesso por nome da coluna
            
            try:
                cursor = conn.cursor()
                
                # Tabela de usuários
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS users (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        email TEXT UNIQUE NOT NULL,
                        password_hash TEXT NOT NULL,
                        role TEXT NOT NULL DEFAULT 'USER',
                        status TEXT NOT NULL DEFAULT 'ACTIVE',
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                
                # Tabela de logs da aplicação
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS app_logs (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        level TEXT NOT NULL,
                        message TEXT NOT NULL,
                        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        module TEXT,
                        user_id INTEGER,
                        FOREIGN KEY (user_id) REFERENCES users (id)
                    )
                """)
                
                # Tabela de configurações
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS app_settings (
                        key TEXT PRIMARY KEY,
                        value TEXT NOT NULL,
                        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                
                # Índices para performance
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_users_email ON users(email)")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_users_status ON users(status)")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_logs_timestamp ON app_logs(timestamp)")
                
                conn.commit()
                
                # Insere dados iniciais se necessário
                self._insert_initial_data(cursor)
                conn.commit()
                
            finally:
                conn.close()
    
    def _insert_initial_data(self, cursor) -> None:
        """Insere dados iniciais no banco"""
        
        # Verifica se já existem usuários
        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]
        
        if user_count == 0:
            # Insere usuário administrador padrão
            import hashlib
            admin_password = hashlib.sha256("admin123".encode()).hexdigest()
            
            cursor.execute("""
                INSERT INTO users (name, email, password_hash, role, status)
                VALUES (?, ?, ?, ?, ?)
            """, ("Administrador", "admin@sistema.com", admin_password, "ADMIN", "ACTIVE"))
            
            # Insere alguns usuários de exemplo
            user_password = hashlib.sha256("user123".encode()).hexdigest()
            
            example_users = [
                ("João Silva", "joao@email.com", user_password, "USER", "ACTIVE"),
                ("Maria Santos", "maria@email.com", user_password, "USER", "ACTIVE"),
                ("Pedro Costa", "pedro@email.com", user_password, "MODERATOR", "INACTIVE"),
            ]
            
            for user in example_users:
                cursor.execute("""
                    INSERT INTO users (name, email, password_hash, role, status)
                    VALUES (?, ?, ?, ?, ?)
                """, user)
            
            print("✅ Dados iniciais inseridos")
        
        # Configurações padrão
        cursor.execute("SELECT COUNT(*) FROM app_settings")
        settings_count = cursor.fetchone()[0]
        
        if settings_count == 0:
            default_settings = [
                ("app_theme", "light"),
                ("auto_backup", "true"),
                ("log_level", "INFO"),
                ("max_users", "1000"),
            ]
            
            for key, value in default_settings:
                cursor.execute("""
                    INSERT INTO app_settings (key, value)
                    VALUES (?, ?)
                """, (key, value))
    
    # =================================================================
    # OPERAÇÕES DE USUÁRIOS
    # =================================================================
    
    def create_user(self, user_data: Dict[str, Any]) -> int:
        """
        Cria novo usuário.
        
        Args:
            user_data: Dados do usuário
            
        Returns:
            ID do usuário criado
        """
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            
            try:
                cursor = conn.cursor()
                
                cursor.execute("""
                    INSERT INTO users (name, email, password_hash, role, status, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    user_data['name'],
                    user_data['email'],
                    user_data['password_hash'],
                    user_data['role'],
                    user_data['status'],
                    user_data['created_at'],
                    user_data['updated_at']
                ))
                
                user_id = cursor.lastrowid
                conn.commit()
                
                return user_id
                
            finally:
                conn.close()
    
    def get_user_by_id(self, user_id: int) -> Optional[Dict[str, Any]]:
        """
        Busca usuário por ID.
        
        Args:
            user_id: ID do usuário
            
        Returns:
            Dados do usuário ou None
        """
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            
            try:
                cursor = conn.cursor()
                
                cursor.execute("""
                    SELECT id, name, email, role, status, created_at, updated_at
                    FROM users WHERE id = ?
                """, (user_id,))
                
                row = cursor.fetchone()
                
                if row:
                    return dict(row)
                
                return None
                
            finally:
                conn.close()
    
    def get_user_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """
        Busca usuário por email.
        
        Args:
            email: Email do usuário
            
        Returns:
            Dados do usuário ou None
        """
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            
            try:
                cursor = conn.cursor()
                
                cursor.execute("""
                    SELECT id, name, email, role, status, created_at, updated_at
                    FROM users WHERE email = ?
                """, (email,))
                
                row = cursor.fetchone()
                
                if row:
                    return dict(row)
                
                return None
                
            finally:
                conn.close()
    
    def list_users(self, limit: int = 1000, offset: int = 0) -> List[Dict[str, Any]]:
        """
        Lista usuários com paginação.
        
        Args:
            limit: Número máximo de registros
            offset: Número de registros para pular
            
        Returns:
            Lista de usuários
        """
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            
            try:
                cursor = conn.cursor()
                
                cursor.execute("""
                    SELECT id, name, email, role, status, created_at, updated_at
                    FROM users
                    ORDER BY created_at DESC
                    LIMIT ? OFFSET ?
                """, (limit, offset))
                
                rows = cursor.fetchall()
                
                return [dict(row) for row in rows]
                
            finally:
                conn.close()
    
    def update_user(self, user_id: int, user_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Atualiza dados do usuário.
        
        Args:
            user_id: ID do usuário
            user_data: Novos dados
            
        Returns:
            Dados atualizados ou None
        """
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            
            try:
                cursor = conn.cursor()
                
                # Constrói query dinamicamente baseada nos campos fornecidos
                set_clauses = []
                values = []
                
                for field in ['name', 'email', 'role', 'status']:
                    if field in user_data:
                        set_clauses.append(f"{field} = ?")
                        values.append(user_data[field])
                
                if 'updated_at' in user_data:
                    set_clauses.append("updated_at = ?")
                    values.append(user_data['updated_at'])
                
                if not set_clauses:
                    return self.get_user_by_id(user_id)
                
                values.append(user_id)
                
                query = f"""
                    UPDATE users 
                    SET {', '.join(set_clauses)}
                    WHERE id = ?
                """
                
                cursor.execute(query, values)
                
                if cursor.rowcount > 0:
                    conn.commit()
                    return self.get_user_by_id(user_id)
                
                return None
                
            finally:
                conn.close()
    
    def delete_user(self, user_id: int) -> bool:
        """
        Remove usuário.
        
        Args:
            user_id: ID do usuário
            
        Returns:
            True se removido com sucesso
        """
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            
            try:
                cursor = conn.cursor()
                
                cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
                
                success = cursor.rowcount > 0
                if success:
                    conn.commit()
                
                return success
                
            finally:
                conn.close()
    
    # =================================================================
    # OPERAÇÕES DE LOGS
    # =================================================================
    
    def log_message(self, level: str, message: str, module: str = None, user_id: int = None) -> None:
        """
        Registra mensagem de log.
        
        Args:
            level: Nível do log (INFO, WARNING, ERROR)
            message: Mensagem do log
            module: Módulo que gerou o log
            user_id: ID do usuário relacionado
        """
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            
            try:
                cursor = conn.cursor()
                
                cursor.execute("""
                    INSERT INTO app_logs (level, message, module, user_id)
                    VALUES (?, ?, ?, ?)
                """, (level, message, module, user_id))
                
                conn.commit()
                
            finally:
                conn.close()
    
    def get_logs(self, limit: int = 100, level: str = None) -> List[Dict[str, Any]]:
        """
        Obtém logs da aplicação.
        
        Args:
            limit: Número máximo de logs
            level: Filtro por nível (opcional)
            
        Returns:
            Lista de logs
        """
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            
            try:
                cursor = conn.cursor()
                
                if level:
                    cursor.execute("""
                        SELECT * FROM app_logs 
                        WHERE level = ?
                        ORDER BY timestamp DESC 
                        LIMIT ?
                    """, (level, limit))
                else:
                    cursor.execute("""
                        SELECT * FROM app_logs 
                        ORDER BY timestamp DESC 
                        LIMIT ?
                    """, (limit,))
                
                rows = cursor.fetchall()
                
                return [dict(row) for row in rows]
                
            finally:
                conn.close()
    
    # =================================================================
    # OPERAÇÕES DE CONFIGURAÇÕES
    # =================================================================
    
    def get_setting(self, key: str) -> Optional[str]:
        """
        Obtém valor de configuração.
        
        Args:
            key: Chave da configuração
            
        Returns:
            Valor da configuração ou None
        """
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            
            try:
                cursor = conn.cursor()
                
                cursor.execute("SELECT value FROM app_settings WHERE key = ?", (key,))
                row = cursor.fetchone()
                
                return row[0] if row else None
                
            finally:
                conn.close()
    
    def set_setting(self, key: str, value: str) -> None:
        """
        Define valor de configuração.
        
        Args:
            key: Chave da configuração
            value: Valor da configuração
        """
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            
            try:
                cursor = conn.cursor()
                
                cursor.execute("""
                    INSERT OR REPLACE INTO app_settings (key, value, updated_at)
                    VALUES (?, ?, ?)
                """, (key, value, datetime.now()))
                
                conn.commit()
                
            finally:
                conn.close()
    
    def get_all_settings(self) -> Dict[str, str]:
        """
        Obtém todas as configurações.
        
        Returns:
            Dicionário com todas as configurações
        """
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            
            try:
                cursor = conn.cursor()
                
                cursor.execute("SELECT key, value FROM app_settings")
                rows = cursor.fetchall()
                
                return {row['key']: row['value'] for row in rows}
                
            finally:
                conn.close()
    
    # =================================================================
    # MÉTODOS UTILITÁRIOS
    # =================================================================
    
    def backup_database(self, backup_path: str) -> bool:
        """
        Cria backup do banco de dados.
        
        Args:
            backup_path: Caminho para o arquivo de backup
            
        Returns:
            True se backup foi criado com sucesso
        """
        
        try:
            import shutil
            shutil.copy2(self.db_path, backup_path)
            return True
        except Exception as e:
            print(f"❌ Erro ao criar backup: {str(e)}")
            return False
    
    def get_database_stats(self) -> Dict[str, Any]:
        """
        Obtém estatísticas do banco de dados.
        
        Returns:
            Estatísticas do banco
        """
        
        with self.lock:
            conn = sqlite3.connect(self.db_path)
            
            try:
                cursor = conn.cursor()
                
                # Contagem de usuários
                cursor.execute("SELECT COUNT(*) FROM users")
                user_count = cursor.fetchone()[0]
                
                # Contagem de logs
                cursor.execute("SELECT COUNT(*) FROM app_logs")
                log_count = cursor.fetchone()[0]
                
                # Tamanho do arquivo
                file_size = os.path.getsize(self.db_path)
                
                return {
                    'user_count': user_count,
                    'log_count': log_count,
                    'file_size_bytes': file_size,
                    'file_size_mb': round(file_size / (1024 * 1024), 2),
                    'db_path': self.db_path
                }
                
            finally:
                conn.close()
    
    def close(self) -> None:
        """Fecha conexões do banco de dados"""
        
        print("📁 Banco de dados fechado")