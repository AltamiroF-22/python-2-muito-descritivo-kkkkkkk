"""
GERENCIADOR DE CONFIGURAÇÕES
=============================

Centraliza o gerenciamento de configurações da aplicação.
Implementa padrão Singleton para configurações globais.
"""

import os
import json
from typing import Dict, Any, Optional
from pathlib import Path


class ConfigManager:
    """
    Gerenciador de configurações da aplicação.
    
    Implementa padrão Singleton para garantir uma única instância.
    Gerencia configurações de arquivo, ambiente e padrões.
    """
    
    _instance = None
    _initialized = False
    
    def __new__(cls):
        """Implementação do padrão Singleton"""
        
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Inicializa o gerenciador apenas uma vez"""
        
        if not self._initialized:
            self._setup_config()
            ConfigManager._initialized = True
            print("✅ ConfigManager inicializado")
    
    def _setup_config(self) -> None:
        """Configura caminhos e carrega configurações"""
        
        # Define diretórios da aplicação
        self.app_dir = Path.home() / "AppDesktopPython"
        self.data_dir = self.app_dir / "data"
        self.config_dir = self.app_dir / "config"
        self.logs_dir = self.app_dir / "logs"
        self.backup_dir = self.app_dir / "backups"
        
        # Cria diretórios se não existirem
        for directory in [self.app_dir, self.data_dir, self.config_dir, self.logs_dir, self.backup_dir]:
            directory.mkdir(parents=True, exist_ok=True)
        
        # Arquivo de configuração principal
        self.config_file = self.config_dir / "app_config.json"
        
        # Carrega configurações
        self._load_config()
    
    def _load_config(self) -> None:
        """Carrega configurações do arquivo ou cria padrões"""
        
        # Configurações padrão
        self.default_config = {
            "app": {
                "name": "App Desktop Python",
                "version": "1.0.0",
                "theme": "light",
                "language": "pt-BR",
                "auto_save": True,
                "auto_backup": True,
                "backup_interval_hours": 24
            },
            "database": {
                "type": "sqlite",
                "auto_vacuum": True,
                "cache_size": 1000,
                "timeout": 30
            },
            "ui": {
                "window_width": 1200,
                "window_height": 800,
                "remember_size": True,
                "remember_position": True,
                "show_splash": True,
                "animation_enabled": True
            },
            "logging": {
                "level": "INFO",
                "max_file_size_mb": 10,
                "max_files": 5,
                "console_output": True
            },
            "performance": {
                "max_users_cache": 1000,
                "cache_ttl_seconds": 300,
                "max_concurrent_tasks": 5,
                "ui_update_interval_ms": 100
            },
            "security": {
                "password_min_length": 8,
                "session_timeout_minutes": 60,
                "max_login_attempts": 3,
                "enable_password_history": True
            }
        }
        
        # Carrega do arquivo se existir
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    file_config = json.load(f)
                
                # Mescla configurações (arquivo sobrescreve padrões)
                self.config = self._merge_configs(self.default_config, file_config)
                
            except Exception as e:
                print(f"⚠️ Erro ao carregar config: {e}. Usando padrões.")
                self.config = self.default_config.copy()
        else:
            # Usa configurações padrão
            self.config = self.default_config.copy()
            self._save_config()
        
        # Sobrescreve com variáveis de ambiente se existirem
        self._load_env_overrides()
    
    def _merge_configs(self, default: Dict, override: Dict) -> Dict:
        """
        Mescla configurações de forma recursiva.
        
        Args:
            default: Configurações padrão
            override: Configurações para sobrescrever
            
        Returns:
            Configurações mescladas
        """
        
        result = default.copy()
        
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._merge_configs(result[key], value)
            else:
                result[key] = value
        
        return result
    
    def _load_env_overrides(self) -> None:
        """Carrega sobrescritas de variáveis de ambiente"""
        
        # Mapeamento de variáveis de ambiente para configurações
        env_mappings = {
            'APP_THEME': ('app', 'theme'),
            'APP_LANGUAGE': ('app', 'language'),
            'DB_TIMEOUT': ('database', 'timeout'),
            'LOG_LEVEL': ('logging', 'level'),
            'WINDOW_WIDTH': ('ui', 'window_width'),
            'WINDOW_HEIGHT': ('ui', 'window_height'),
            'MAX_USERS_CACHE': ('performance', 'max_users_cache'),
            'PASSWORD_MIN_LENGTH': ('security', 'password_min_length'),
        }
        
        for env_var, (section, key) in env_mappings.items():
            env_value = os.getenv(env_var)
            if env_value is not None:
                # Converte tipos apropriados
                if key in ['timeout', 'window_width', 'window_height', 'max_users_cache', 'password_min_length']:
                    try:
                        env_value = int(env_value)
                    except ValueError:
                        continue
                elif key in ['auto_save', 'auto_backup', 'remember_size', 'remember_position']:
                    env_value = env_value.lower() in ('true', '1', 'yes', 'on')
                
                self.config[section][key] = env_value
    
    def _save_config(self) -> None:
        """Salva configurações no arquivo"""
        
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4, ensure_ascii=False)
            
        except Exception as e:
            print(f"❌ Erro ao salvar configurações: {e}")
    
    # =================================================================
    # MÉTODOS PÚBLICOS PARA ACESSO ÀS CONFIGURAÇÕES
    # =================================================================
    
    def get(self, section: str, key: str, default: Any = None) -> Any:
        """
        Obtém valor de configuração.
        
        Args:
            section: Seção da configuração
            key: Chave da configuração
            default: Valor padrão se não encontrado
            
        Returns:
            Valor da configuração
        """
        
        return self.config.get(section, {}).get(key, default)
    
    def set(self, section: str, key: str, value: Any, save: bool = True) -> None:
        """
        Define valor de configuração.
        
        Args:
            section: Seção da configuração
            key: Chave da configuração
            value: Novo valor
            save: Se deve salvar imediatamente no arquivo
        """
        
        if section not in self.config:
            self.config[section] = {}
        
        self.config[section][key] = value
        
        if save:
            self._save_config()
    
    def get_section(self, section: str) -> Dict[str, Any]:
        """
        Obtém seção completa de configurações.
        
        Args:
            section: Nome da seção
            
        Returns:
            Dicionário com todas as configurações da seção
        """
        
        return self.config.get(section, {})
    
    def update_section(self, section: str, updates: Dict[str, Any], save: bool = True) -> None:
        """
        Atualiza múltiplas configurações de uma seção.
        
        Args:
            section: Nome da seção
            updates: Dicionário com atualizações
            save: Se deve salvar imediatamente
        """
        
        if section not in self.config:
            self.config[section] = {}
        
        self.config[section].update(updates)
        
        if save:
            self._save_config()
    
    # =================================================================
    # MÉTODOS ESPECÍFICOS DA APLICAÇÃO
    # =================================================================
    
    def get_db_path(self) -> str:
        """Obtém caminho do banco de dados"""
        
        return str(self.data_dir / "app_database.db")
    
    def get_log_path(self) -> str:
        """Obtém caminho do arquivo de log"""
        
        return str(self.logs_dir / "app.log")
    
    def get_backup_path(self, filename: str = None) -> str:
        """
        Obtém caminho para arquivo de backup.
        
        Args:
            filename: Nome do arquivo (opcional)
            
        Returns:
            Caminho completo do backup
        """
        
        if filename is None:
            from datetime import datetime
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"backup_{timestamp}.db"
        
        return str(self.backup_dir / filename)
    
    def get_app_info(self) -> Dict[str, str]:
        """Obtém informações da aplicação"""
        
        return {
            "name": self.get("app", "name"),
            "version": self.get("app", "version"),
            "config_dir": str(self.config_dir),
            "data_dir": str(self.data_dir),
            "logs_dir": str(self.logs_dir),
            "backup_dir": str(self.backup_dir)
        }
    
    def get_ui_config(self) -> Dict[str, Any]:
        """Obtém configurações da interface"""
        
        return self.get_section("ui")
    
    def get_performance_config(self) -> Dict[str, Any]:
        """Obtém configurações de performance"""
        
        return self.get_section("performance")
    
    def get_security_config(self) -> Dict[str, Any]:
        """Obtém configurações de segurança"""
        
        return self.get_section("security")
    
    def is_dark_theme(self) -> bool:
        """Verifica se o tema escuro está ativo"""
        
        return self.get("app", "theme", "light") == "dark"
    
    def should_auto_backup(self) -> bool:
        """Verifica se backup automático está habilitado"""
        
        return self.get("app", "auto_backup", True)
    
    def get_backup_interval(self) -> int:
        """Obtém intervalo de backup em horas"""
        
        return self.get("app", "backup_interval_hours", 24)
    
    # =================================================================
    # MÉTODOS DE VALIDAÇÃO E VERIFICAÇÃO
    # =================================================================
    
    def validate_config(self) -> Dict[str, list]:
        """
        Valida configurações atuais.
        
        Returns:
            Dicionário com erros encontrados por seção
        """
        
        errors = {}
        
        # Validação da seção app
        app_errors = []
        if not isinstance(self.get("app", "name"), str):
            app_errors.append("Nome da aplicação deve ser string")
        
        theme = self.get("app", "theme")
        if theme not in ["light", "dark"]:
            app_errors.append("Tema deve ser 'light' ou 'dark'")
        
        if app_errors:
            errors["app"] = app_errors
        
        # Validação da seção UI
        ui_errors = []
        width = self.get("ui", "window_width")
        if not isinstance(width, int) or width < 800:
            ui_errors.append("Largura da janela deve ser pelo menos 800")
        
        height = self.get("ui", "window_height")
        if not isinstance(height, int) or height < 600:
            ui_errors.append("Altura da janela deve ser pelo menos 600")
        
        if ui_errors:
            errors["ui"] = ui_errors
        
        # Validação da seção segurança
        security_errors = []
        min_pass = self.get("security", "password_min_length")
        if not isinstance(min_pass, int) or min_pass < 6:
            security_errors.append("Comprimento mínimo da senha deve ser pelo menos 6")
        
        if security_errors:
            errors["security"] = security_errors
        
        return errors
    
    def reset_to_defaults(self, section: str = None) -> None:
        """
        Reseta configurações para padrões.
        
        Args:
            section: Seção específica (None para todas)
        """
        
        if section:
            if section in self.default_config:
                self.config[section] = self.default_config[section].copy()
        else:
            self.config = self.default_config.copy()
        
        self._save_config()
    
    def export_config(self, export_path: str) -> bool:
        """
        Exporta configurações para arquivo.
        
        Args:
            export_path: Caminho do arquivo de exportação
            
        Returns:
            True se exportado com sucesso
        """
        
        try:
            with open(export_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"❌ Erro ao exportar configurações: {e}")
            return False
    
    def import_config(self, import_path: str) -> bool:
        """
        Importa configurações de arquivo.
        
        Args:
            import_path: Caminho do arquivo de importação
            
        Returns:
            True se importado com sucesso
        """
        
        try:
            with open(import_path, 'r', encoding='utf-8') as f:
                imported_config = json.load(f)
            
            # Valida configurações importadas
            temp_config = self._merge_configs(self.default_config, imported_config)
            
            # Se válido, aplica
            self.config = temp_config
            self._save_config()
            
            return True
        except Exception as e:
            print(f"❌ Erro ao importar configurações: {e}")
            return False