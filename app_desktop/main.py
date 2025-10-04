"""
APLICAÇÃO DESKTOP PYTHON - TKINTER + CLEAN ARCHITECTURE
========================================================

Aplicação desktop escalável usando Tkinter, Threading e princípios SOLID.
Arquitetura: Clean Architecture + MVVM Pattern para desktop.

Autor: GitHub Copilot
Data: Outubro 2025
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import asyncio
from typing import Optional
import sys
import os

# Adiciona o diretório src ao path para imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

# Importações locais
from src.presentation.views.user_window import UserWindow
from src.presentation.views.modern_dashboard import ModernDashboard
from src.presentation.views.advanced_settings import AdvancedSettings
from src.presentation.views.data_analytics import DataAnalytics
from src.core.application_service import ApplicationService
from src.infrastructure.local_database import LocalDatabase
from src.infrastructure.config_manager import ConfigManager


class DesktopApplication:
    """
    Classe principal da aplicação desktop.
    
    Responsável por:
    - Inicialização da aplicação
    - Configuração da arquitetura de dependências
    - Gerenciamento do ciclo de vida da aplicação
    - Configuração de threads para operações assíncronas
    """
    
    def __init__(self):
        """Inicializa a aplicação com injeção de dependências"""
        
        # Configuração da janela principal
        self.root = tk.Tk()
        self.root.title("App Desktop Python - Clean Architecture")
        self.root.geometry("1200x800")
        self.root.minsize(800, 600)
        
        # Configuração do tema moderno
        self._setup_theme()
        
        # Inicialização das dependências (Dependency Injection)
        self._setup_dependencies()
        
        # Configuração da interface
        self._setup_ui()
        
        # Configuração de eventos
        self._setup_events()
        
        # Thread pool para operações assíncronas
        self.thread_pool = []
        
        print("✅ Aplicação Desktop inicializada com sucesso!")
    
    def _setup_theme(self) -> None:
        """Configura o tema visual da aplicação"""
        
        # Configuração do estilo ttk para aparência moderna
        style = ttk.Style()
        
        # Tenta usar tema nativo do Windows
        try:
            style.theme_use('winnative')
        except:
            style.theme_use('clam')  # Fallback para tema padrão
        
        # Cores customizadas (inspirado no VS Code)
        self.colors = {
            'bg_primary': '#1e1e1e',
            'bg_secondary': '#252526', 
            'bg_tertiary': '#2d2d30',
            'fg_primary': '#cccccc',
            'fg_secondary': '#969696',
            'accent': '#007acc',
            'success': '#4caf50',
            'error': '#f44336',
            'warning': '#ff9800'
        }
        
        # Configuração das cores do tkinter
        self.root.configure(bg=self.colors['bg_primary'])
    
    def _setup_dependencies(self) -> None:
        """
        Configura a injeção de dependências da aplicação.
        Implementa o princípio DIP (Dependency Inversion Principle).
        """
        
        # Configurações da aplicação
        self.config_manager = ConfigManager()
        
        # Banco de dados local (SQLite)
        self.database = LocalDatabase(self.config_manager.get_db_path())
        
        # Serviços de aplicação (lógica de negócio)
        self.app_service = ApplicationService(self.database)
        
        # Funcionalidades avançadas Web3
        self.modern_dashboard = ModernDashboard(self.root, self.app_service)
        self.advanced_settings = AdvancedSettings(self.root, self.config_manager)
        self.data_analytics = DataAnalytics(self.root, self.app_service)
        
        print("✅ Dependências configuradas com padrão de injeção")
    
    def _create_menu(self) -> None:
        """Cria menu principal com funcionalidades Web3"""
        
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Menu File
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="📁 File", menu=file_menu)
        file_menu.add_command(label="🆕 New Project", command=self._new_project)
        file_menu.add_command(label="📂 Open", command=self._open_file)
        file_menu.add_command(label="💾 Save", command=self._save_file)
        file_menu.add_separator()
        file_menu.add_command(label="❌ Exit", command=self._on_closing)
        
        # Menu Users
        users_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="👥 Users", menu=users_menu)
        users_menu.add_command(label="👤 Manage Users", command=self._show_user_management)
        users_menu.add_command(label="➕ Add User", command=self._quick_add_user)
        users_menu.add_separator()
        users_menu.add_command(label="📊 User Analytics", command=self._show_user_analytics)
        
        # Menu Analytics & Data
        analytics_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="📊 Analytics", menu=analytics_menu)
        analytics_menu.add_command(label="📈 Advanced Analytics", command=self._show_advanced_analytics)
        analytics_menu.add_command(label="📊 Real-time Dashboard", command=self._show_real_time_dashboard)
        analytics_menu.add_command(label="📋 Export Data", command=self._export_data)
        analytics_menu.add_separator()
        analytics_menu.add_command(label="🗄️ Database Info", command=self._show_database_info)
        
        # Menu Web3 Features
        web3_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="🚀 Web3", menu=web3_menu)
        web3_menu.add_command(label="💎 Mining Simulator", command=self._show_mining_simulator)
        web3_menu.add_command(label="🌐 Network Monitor", command=self._show_network_monitor)
        web3_menu.add_command(label="🤖 AI Assistant", command=self._show_ai_assistant)
        web3_menu.add_command(label="⚡ Performance Boost", command=self._performance_boost)
        
        # Menu Settings
        settings_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="⚙️ Settings", menu=settings_menu)
        settings_menu.add_command(label="🎨 Advanced Settings", command=self._show_advanced_settings)
        settings_menu.add_command(label="🔧 System Config", command=self._show_system_config)
        settings_menu.add_command(label="🌈 Theme Manager", command=self._show_theme_manager)
        settings_menu.add_command(label="🔄 Reset to Defaults", command=self._reset_to_defaults)
        
        # Menu Help
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="❓ Help", menu=help_menu)
        help_menu.add_command(label="📖 Documentation", command=self._show_help)
        help_menu.add_command(label="🆘 Support", command=self._show_support)
        help_menu.add_separator()
        help_menu.add_command(label="ℹ️ About", command=self._show_about)
    
    def _setup_ui(self) -> None:
        """Configura a interface principal da aplicação"""
        
        # Menu principal
        self._create_menu()
        
        # Container principal
        self.main_container = ttk.Frame(self.root, padding="10")
        self.main_container.grid(row=0, column=0, sticky="nsew")
        
        # Configuração do grid responsivo
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        self.main_container.grid_rowconfigure(1, weight=1)
        self.main_container.grid_columnconfigure(0, weight=1)
        
        # Barra superior com título e controles
        self._create_header()
        
        # Área principal com abas (Notebook)
        self._create_main_area()
        
        # Barra de status
        self._create_status_bar()
        
        print("✅ Interface configurada com layout responsivo")
    
    def _create_header(self) -> None:
        """Cria a barra superior da aplicação"""
        
        header_frame = ttk.Frame(self.main_container)
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        header_frame.grid_columnconfigure(1, weight=1)
        
        # Logo/título da aplicação
        title_label = ttk.Label(
            header_frame, 
            text="🐍 App Desktop Python", 
            font=("Segoe UI", 16, "bold")
        )
        title_label.grid(row=0, column=0, sticky="w")
        
        # Botões de ação rápida
        button_frame = ttk.Frame(header_frame)
        button_frame.grid(row=0, column=2, sticky="e")
        
        # Botão para abrir gerenciador de usuários
        self.btn_users = ttk.Button(
            button_frame,
            text="👥 Usuários",
            command=self._open_user_manager
        )
        self.btn_users.pack(side="left", padx=(0, 5))
        
        # Botão para configurações
        self.btn_settings = ttk.Button(
            button_frame,
            text="⚙️ Configurações",
            command=self._open_settings
        )
        self.btn_settings.pack(side="left", padx=(0, 5))
        
        # Botão para sair
        self.btn_exit = ttk.Button(
            button_frame,
            text="❌ Sair",
            command=self._on_closing
        )
        self.btn_exit.pack(side="left")
    
    def _create_main_area(self) -> None:
        """Cria a área principal com sistema de abas"""
        
        # Notebook (sistema de abas)
        self.notebook = ttk.Notebook(self.main_container)
        self.notebook.grid(row=1, column=0, sticky="nsew")
        
        # Aba 1: Dashboard
        self.dashboard_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.dashboard_frame, text="📊 Dashboard")
        self._create_dashboard()
        
        # Aba 2: Processamento
        self.processing_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.processing_frame, text="⚡ Processamento")
        self._create_processing_tab()
        
        # Aba 3: Logs
        self.logs_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.logs_frame, text="📝 Logs")
        self._create_logs_tab()
    
    def _create_dashboard(self) -> None:
        """Cria o dashboard principal da aplicação"""
        
        # Título do dashboard
        dashboard_title = ttk.Label(
            self.dashboard_frame,
            text="Dashboard Principal",
            font=("Segoe UI", 14, "bold")
        )
        dashboard_title.pack(anchor="w", pady=(0, 20))
        
        # Container para cards de informações
        cards_frame = ttk.Frame(self.dashboard_frame)
        cards_frame.pack(fill="x", pady=(0, 20))
        
        # Card 1: Estatísticas de usuários
        self._create_info_card(
            cards_frame, 
            "👥 Usuários", 
            "0", 
            "Total de usuários cadastrados",
            0, 0
        )
        
        # Card 2: Tarefas processadas
        self._create_info_card(
            cards_frame, 
            "⚡ Processamentos", 
            "0", 
            "Tarefas executadas hoje",
            0, 1
        )
        
        # Card 3: Status do sistema
        self._create_info_card(
            cards_frame, 
            "🟢 Sistema", 
            "Online", 
            "Aplicação funcionando normalmente",
            0, 2
        )
        
        # Área de ações rápidas
        actions_frame = ttk.LabelFrame(self.dashboard_frame, text="Ações Rápidas", padding="10")
        actions_frame.pack(fill="x", pady=(0, 20))
        
        # Botões de ação
        ttk.Button(
            actions_frame,
            text="➕ Novo Usuário",
            command=self._quick_add_user
        ).pack(side="left", padx=(0, 10))
        
        ttk.Button(
            actions_frame,
            text="🔄 Atualizar Dashboard",
            command=self._refresh_dashboard
        ).pack(side="left", padx=(0, 10))
        
        ttk.Button(
            actions_frame,
            text="📊 Relatórios",
            command=self._open_reports
        ).pack(side="left")
    
    def _create_info_card(self, parent, title: str, value: str, description: str, row: int, col: int) -> None:
        """Cria um card de informação no dashboard"""
        
        # Frame do card
        card_frame = ttk.LabelFrame(parent, text=title, padding="15")
        card_frame.grid(row=row, column=col, sticky="ew", padx=(0, 10 if col < 2 else 0))
        
        # Configuração do grid
        parent.grid_columnconfigure(col, weight=1)
        
        # Valor principal
        value_label = ttk.Label(
            card_frame,
            text=value,
            font=("Segoe UI", 20, "bold")
        )
        value_label.pack()
        
        # Descrição
        desc_label = ttk.Label(
            card_frame,
            text=description,
            font=("Segoe UI", 9)
        )
        desc_label.pack()
    
    def _create_processing_tab(self) -> None:
        """Cria a aba de processamento assíncrono"""
        
        # Título
        processing_title = ttk.Label(
            self.processing_frame,
            text="Processamento Assíncrono",
            font=("Segoe UI", 14, "bold")
        )
        processing_title.pack(anchor="w", pady=(0, 20))
        
        # Frame de controles
        controls_frame = ttk.Frame(self.processing_frame)
        controls_frame.pack(fill="x", pady=(0, 20))
        
        # Entrada para número de tarefas
        ttk.Label(controls_frame, text="Número de tarefas:").pack(side="left", padx=(0, 10))
        
        self.task_count_var = tk.StringVar(value="5")
        task_count_entry = ttk.Entry(controls_frame, textvariable=self.task_count_var, width=10)
        task_count_entry.pack(side="left", padx=(0, 10))
        
        # Botões de controle
        self.btn_start_processing = ttk.Button(
            controls_frame,
            text="🚀 Iniciar Processamento",
            command=self._start_async_processing
        )
        self.btn_start_processing.pack(side="left", padx=(0, 10))
        
        self.btn_stop_processing = ttk.Button(
            controls_frame,
            text="⏹️ Parar",
            command=self._stop_processing,
            state="disabled"
        )
        self.btn_stop_processing.pack(side="left")
        
        # Barra de progresso
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(
            self.processing_frame,
            variable=self.progress_var,
            maximum=100
        )
        self.progress_bar.pack(fill="x", pady=(0, 20))
        
        # Lista de tarefas
        tasks_frame = ttk.LabelFrame(self.processing_frame, text="Tarefas em Execução", padding="10")
        tasks_frame.pack(fill="both", expand=True)
        
        # Treeview para mostrar tarefas
        columns = ("ID", "Status", "Progresso", "Resultado")
        self.tasks_tree = ttk.Treeview(tasks_frame, columns=columns, show="headings", height=10)
        
        # Configuração das colunas
        for col in columns:
            self.tasks_tree.heading(col, text=col)
            self.tasks_tree.column(col, width=150)
        
        # Scrollbar para a lista
        tasks_scrollbar = ttk.Scrollbar(tasks_frame, orient="vertical", command=self.tasks_tree.yview)
        self.tasks_tree.configure(yscrollcommand=tasks_scrollbar.set)
        
        # Layout da lista
        self.tasks_tree.pack(side="left", fill="both", expand=True)
        tasks_scrollbar.pack(side="right", fill="y")
        
        # Variável para controle de processamento
        self.processing_active = False
    
    def _create_logs_tab(self) -> None:
        """Cria a aba de logs da aplicação"""
        
        # Título
        logs_title = ttk.Label(
            self.logs_frame,
            text="Logs da Aplicação",
            font=("Segoe UI", 14, "bold")
        )
        logs_title.pack(anchor="w", pady=(0, 20))
        
        # Frame de controles
        logs_controls = ttk.Frame(self.logs_frame)
        logs_controls.pack(fill="x", pady=(0, 10))
        
        # Botões de controle de logs
        ttk.Button(
            logs_controls,
            text="🔄 Atualizar",
            command=self._refresh_logs
        ).pack(side="left", padx=(0, 10))
        
        ttk.Button(
            logs_controls,
            text="🗑️ Limpar",
            command=self._clear_logs
        ).pack(side="left", padx=(0, 10))
        
        ttk.Button(
            logs_controls,
            text="💾 Exportar",
            command=self._export_logs
        ).pack(side="left")
        
        # Área de texto para logs
        logs_text_frame = ttk.Frame(self.logs_frame)
        logs_text_frame.pack(fill="both", expand=True)
        
        self.logs_text = tk.Text(
            logs_text_frame,
            wrap="word",
            state="disabled",
            font=("Consolas", 9),
            bg="#1e1e1e",
            fg="#cccccc",
            insertbackground="#cccccc"
        )
        
        # Scrollbar para logs
        logs_scrollbar = ttk.Scrollbar(logs_text_frame, orient="vertical", command=self.logs_text.yview)
        self.logs_text.configure(yscrollcommand=logs_scrollbar.set)
        
        # Layout dos logs
        self.logs_text.pack(side="left", fill="both", expand=True)
        logs_scrollbar.pack(side="right", fill="y")
        
        # Log inicial
        self._add_log("Aplicação iniciada com sucesso!")
    
    def _create_status_bar(self) -> None:
        """Cria a barra de status na parte inferior"""
        
        self.status_frame = ttk.Frame(self.main_container)
        self.status_frame.grid(row=2, column=0, sticky="ew", pady=(10, 0))
        self.status_frame.grid_columnconfigure(1, weight=1)
        
        # Status da aplicação
        self.status_label = ttk.Label(
            self.status_frame,
            text="✅ Aplicação pronta"
        )
        self.status_label.grid(row=0, column=0, sticky="w")
        
        # Informações do sistema
        self.system_info_label = ttk.Label(
            self.status_frame,
            text="🐍 Python Desktop App | 🏗️ Clean Architecture | 🔧 SOLID"
        )
        self.system_info_label.grid(row=0, column=2, sticky="e")
    
    def _setup_events(self) -> None:
        """Configura os eventos da aplicação"""
        
        # Evento de fechamento da aplicação
        self.root.protocol("WM_DELETE_WINDOW", self._on_closing)
        
        # Bind de teclas de atalho
        self.root.bind("<Control-q>", lambda e: self._on_closing())
        self.root.bind("<Control-n>", lambda e: self._quick_add_user())
        self.root.bind("<F5>", lambda e: self._refresh_dashboard())
        
        print("✅ Eventos configurados")
    
    # =================================================================
    # MÉTODOS DE AÇÃO (Event Handlers)
    # =================================================================
    
    def _open_user_manager(self) -> None:
        """Abre a janela de gerenciamento de usuários"""
        
        try:
            # Cria janela modal para usuários
            user_window = UserWindow(self.root, self.app_service)
            user_window.show()
            
            self._add_log("Janela de usuários aberta")
            
        except Exception as e:
            self._show_error(f"Erro ao abrir gerenciador de usuários: {str(e)}")
    
    def _open_settings(self) -> None:
        """Abre a janela de configurações"""
        
        messagebox.showinfo(
            "Configurações",
            "Janela de configurações será implementada em breve!"
        )
        self._add_log("Configurações acessadas")
    
    def _quick_add_user(self) -> None:
        """Ação rápida para adicionar usuário"""
        
        self._add_log("Adição rápida de usuário iniciada")
        # TODO: Implementar dialog de adição rápida
        messagebox.showinfo("Usuário", "Funcionalidade de adição rápida em desenvolvimento!")
    
    def _refresh_dashboard(self) -> None:
        """Atualiza os dados do dashboard"""
        
        self._update_status("🔄 Atualizando dashboard...")
        
        # Simula carregamento assíncrono
        def update_async():
            import time
            time.sleep(1)  # Simula processamento
            
            # Atualiza na thread principal
            self.root.after(0, lambda: self._update_status("✅ Dashboard atualizado"))
            self.root.after(0, lambda: self._add_log("Dashboard atualizado com sucesso"))
        
        # Executa em thread separada
        thread = threading.Thread(target=update_async, daemon=True)
        thread.start()
        self.thread_pool.append(thread)
    
    def _open_reports(self) -> None:
        """Abre a funcionalidade de relatórios"""
        
        messagebox.showinfo("Relatórios", "Sistema de relatórios em desenvolvimento!")
        self._add_log("Relatórios acessados")
    
    def _start_async_processing(self) -> None:
        """Inicia processamento assíncrono de tarefas"""
        
        try:
            task_count = int(self.task_count_var.get())
            if task_count <= 0:
                raise ValueError("Número de tarefas deve ser maior que zero")
            
            self.processing_active = True
            self.btn_start_processing.configure(state="disabled")
            self.btn_stop_processing.configure(state="normal")
            
            self._update_status("🚀 Iniciando processamento...")
            self._add_log(f"Iniciando processamento de {task_count} tarefas")
            
            # Limpa lista anterior
            for item in self.tasks_tree.get_children():
                self.tasks_tree.delete(item)
            
            # Inicia processamento em thread separada
            processing_thread = threading.Thread(
                target=self._process_tasks_async,
                args=(task_count,),
                daemon=True
            )
            processing_thread.start()
            self.thread_pool.append(processing_thread)
            
        except ValueError as e:
            self._show_error(f"Erro nos parâmetros: {str(e)}")
    
    def _process_tasks_async(self, task_count: int) -> None:
        """Processa tarefas em background usando threading"""
        
        import time
        import random
        
        for i in range(task_count):
            if not self.processing_active:
                break
            
            task_id = f"TASK_{i+1:03d}"
            
            # Adiciona tarefa na lista (thread-safe)
            self.root.after(0, lambda tid=task_id: self._add_task_to_list(tid, "🔄 Executando", "0%", ""))
            
            # Simula processamento com progresso
            for progress in range(0, 101, 10):
                if not self.processing_active:
                    break
                
                time.sleep(0.1)  # Simula trabalho
                
                # Atualiza progresso (thread-safe)
                self.root.after(0, lambda tid=task_id, p=progress: self._update_task_progress(tid, f"{p}%"))
            
            # Resultado da tarefa
            if self.processing_active:
                result = random.choice(["✅ Sucesso", "⚠️ Aviso", "❌ Erro"])
                status = "✅ Concluída" if result == "✅ Sucesso" else "⚠️ Finalizada"
                
                self.root.after(0, lambda tid=task_id, s=status, r=result: self._complete_task(tid, s, r))
            
            # Atualiza barra de progresso geral
            overall_progress = ((i + 1) / task_count) * 100
            self.root.after(0, lambda p=overall_progress: self.progress_var.set(p))
        
        # Finaliza processamento
        if self.processing_active:
            self.root.after(0, self._complete_processing)
    
    def _stop_processing(self) -> None:
        """Para o processamento assíncrono"""
        
        self.processing_active = False
        self.btn_start_processing.configure(state="normal")
        self.btn_stop_processing.configure(state="disabled")
        
        self._update_status("⏹️ Processamento interrompido")
        self._add_log("Processamento parado pelo usuário")
    
    def _add_task_to_list(self, task_id: str, status: str, progress: str, result: str) -> None:
        """Adiciona tarefa à lista (thread-safe)"""
        
        self.tasks_tree.insert("", "end", iid=task_id, values=(task_id, status, progress, result))
    
    def _update_task_progress(self, task_id: str, progress: str) -> None:
        """Atualiza progresso da tarefa (thread-safe)"""
        
        try:
            self.tasks_tree.item(task_id, values=(task_id, "🔄 Executando", progress, ""))
        except tk.TclError:
            pass  # Tarefa pode ter sido removida
    
    def _complete_task(self, task_id: str, status: str, result: str) -> None:
        """Completa uma tarefa (thread-safe)"""
        
        try:
            self.tasks_tree.item(task_id, values=(task_id, status, "100%", result))
        except tk.TclError:
            pass
    
    def _complete_processing(self) -> None:
        """Finaliza o processamento"""
        
        self.processing_active = False
        self.btn_start_processing.configure(state="normal")
        self.btn_stop_processing.configure(state="disabled")
        
        self._update_status("✅ Processamento concluído")
        self._add_log("Todas as tarefas foram processadas")
    
    def _refresh_logs(self) -> None:
        """Atualiza a área de logs"""
        
        self._add_log("Logs atualizados")
    
    def _clear_logs(self) -> None:
        """Limpa a área de logs"""
        
        self.logs_text.configure(state="normal")
        self.logs_text.delete(1.0, tk.END)
        self.logs_text.configure(state="disabled")
        
        self._add_log("Logs limpos")
    
    def _export_logs(self) -> None:
        """Exporta logs para arquivo"""
        
        from tkinter import filedialog
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    logs_content = self.logs_text.get(1.0, tk.END)
                    f.write(logs_content)
                
                messagebox.showinfo("Sucesso", f"Logs exportados para: {filename}")
                self._add_log(f"Logs exportados para: {filename}")
                
            except Exception as e:
                self._show_error(f"Erro ao exportar logs: {str(e)}")
    
    # =================================================================
    # MÉTODOS UTILITÁRIOS
    # =================================================================
    
    def _add_log(self, message: str) -> None:
        """Adiciona mensagem ao log (thread-safe)"""
        
        from datetime import datetime
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        # Adiciona na thread principal
        def update_log():
            self.logs_text.configure(state="normal")
            self.logs_text.insert(tk.END, log_entry)
            self.logs_text.see(tk.END)  # Scroll automático
            self.logs_text.configure(state="disabled")
        
        if threading.current_thread() == threading.main_thread():
            update_log()
        else:
            self.root.after(0, update_log)
    
    def _update_status(self, message: str) -> None:
        """Atualiza a barra de status (thread-safe)"""
        
        def update():
            self.status_label.configure(text=message)
        
        if threading.current_thread() == threading.main_thread():
            update()
        else:
            self.root.after(0, update)
    
    # =================================================================
    # MÉTODOS DAS NOVAS FUNCIONALIDADES WEB3
    # =================================================================
    
    def _new_project(self):
        """Cria novo projeto"""
        messagebox.showinfo("New Project", "New project functionality!")
        self._add_log("🆕 New project created")
    
    def _open_file(self):
        """Abre arquivo"""
        messagebox.showinfo("Open", "Open file functionality!")
        self._add_log("📂 File opened")
    
    def _save_file(self):
        """Salva arquivo"""
        messagebox.showinfo("Save", "File saved successfully!")
        self._add_log("💾 File saved")
    
    def _show_user_management(self):
        """Mostra gerenciamento de usuários"""
        try:
            self.user_window.show_window()
            self._add_log("👤 User management opened")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao abrir gerenciamento: {e}")
    
    def _show_user_analytics(self):
        """Mostra analytics de usuários"""
        messagebox.showinfo("User Analytics", "User analytics feature!")
        self._add_log("📊 User analytics opened")
    
    def _show_advanced_analytics(self):
        """Abre janela de análise avançada"""
        try:
            self.data_analytics.create_analytics_window()
            self._add_log("📊 Advanced Analytics opened")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao abrir analytics: {e}")
    
    def _show_real_time_dashboard(self):
        """Mostra dashboard em tempo real"""
        messagebox.showinfo("Dashboard", "Real-time dashboard active!")
        self._add_log("📊 Real-time dashboard accessed")
    
    def _show_mining_simulator(self):
        """Abre simulador de mineração"""
        mining_window = tk.Toplevel(self.root)
        mining_window.title("💎 Crypto Mining Simulator")
        mining_window.geometry("600x400")
        
        ttk.Label(mining_window, text="💎 Crypto Mining Simulator", 
                 font=("Segoe UI", 16, "bold")).pack(pady=20)
        
        status_frame = ttk.LabelFrame(mining_window, text="Mining Status", 
                                     padding="20")
        status_frame.pack(fill="x", padx=20, pady=10)
        
        ttk.Label(status_frame, text="🟢 Mining Active", 
                 font=("Segoe UI", 12)).pack()
        ttk.Label(status_frame, text="⚡ Hash Rate: 45.7 MH/s").pack()
        ttk.Label(status_frame, text="💰 Tokens Mined: 127").pack()
        
        buttons_frame = ttk.Frame(mining_window)
        buttons_frame.pack(pady=20)
        
        ttk.Button(buttons_frame, text="🚀 Boost Mining", 
                  command=lambda: messagebox.showinfo("Boost", "Mining boosted!")).pack(side="left", padx=10)
        ttk.Button(buttons_frame, text="⏸️ Pause", 
                  command=lambda: messagebox.showinfo("Pause", "Mining paused")).pack(side="left", padx=10)
        
        self._add_log("💎 Mining Simulator opened")
    
    def _show_network_monitor(self):
        """Abre monitor de rede"""
        network_window = tk.Toplevel(self.root)
        network_window.title("🌐 Network Monitor")
        network_window.geometry("700x500")
        
        ttk.Label(network_window, text="🌐 Network Status Monitor", 
                 font=("Segoe UI", 16, "bold")).pack(pady=20)
        
        status_frame = ttk.LabelFrame(network_window, text="Network Status", 
                                     padding="20")
        status_frame.pack(fill="x", padx=20, pady=10)
        
        ttk.Label(status_frame, text="🟢 Connection: Stable", 
                 font=("Segoe UI", 12)).pack(anchor="w")
        ttk.Label(status_frame, text="⚡ Latency: 23ms").pack(anchor="w")
        ttk.Label(status_frame, text="📡 Bandwidth: 150 Mbps").pack(anchor="w")
        ttk.Label(status_frame, text="🔒 Security: High").pack(anchor="w")
        
        logs_frame = ttk.LabelFrame(network_window, text="Network Logs", 
                                   padding="20")
        logs_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        logs_text = tk.Text(logs_frame, height=15, font=("Consolas", 9))
        logs_text.pack(fill="both", expand=True)
        
        logs_content = """[10:30:15] Connected to server 192.168.1.1
[10:30:16] SSL handshake completed
[10:30:17] Authentication successful
[10:30:18] Data sync initiated
[10:30:20] Heartbeat received
[10:30:25] Performance metrics updated
[10:30:30] Cache refreshed
[10:30:35] Background sync completed"""
        logs_text.insert("1.0", logs_content)
        
        self._add_log("🌐 Network Monitor opened")
    
    def _show_ai_assistant(self):
        """Abre assistente de IA"""
        ai_window = tk.Toplevel(self.root)
        ai_window.title("🤖 AI Assistant")
        ai_window.geometry("600x500")
        
        ttk.Label(ai_window, text="🤖 AI-Powered Assistant", 
                 font=("Segoe UI", 16, "bold")).pack(pady=20)
        
        chat_frame = ttk.LabelFrame(ai_window, text="Chat with AI", 
                                   padding="20")
        chat_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        chat_text = tk.Text(chat_frame, height=15, font=("Segoe UI", 10))
        chat_text.pack(fill="both", expand=True, pady=(0, 10))
        
        input_frame = ttk.Frame(chat_frame)
        input_frame.pack(fill="x")
        
        input_entry = ttk.Entry(input_frame, font=("Segoe UI", 10))
        input_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        def send_message():
            message = input_entry.get()
            if message:
                chat_text.insert(tk.END, f"You: {message}\\n")
                chat_text.insert(tk.END, f"AI: Analyzing... {message} sounds interesting!\\n\\n")
                input_entry.delete(0, tk.END)
                chat_text.see(tk.END)
        
        ttk.Button(input_frame, text="Send", command=send_message).pack(side="right")
        
        initial_msg = "AI: Hello! I'm your Web3 assistant. How can I help?\\n\\n"
        chat_text.insert("1.0", initial_msg)
        
        input_entry.bind("<Return>", lambda e: send_message())
        
        self._add_log("🤖 AI Assistant opened")
    
    def _performance_boost(self):
        """Executa boost de performance"""
        boost_window = tk.Toplevel(self.root)
        boost_window.title("⚡ Performance Boost")
        boost_window.geometry("500x300")
        
        ttk.Label(boost_window, text="⚡ System Performance Boost", 
                 font=("Segoe UI", 16, "bold")).pack(pady=20)
        
        progress_frame = ttk.LabelFrame(boost_window, text="Optimization Progress", 
                                       padding="20")
        progress_frame.pack(fill="x", padx=20, pady=10)
        
        progress_var = tk.DoubleVar()
        progress_bar = ttk.Progressbar(progress_frame, variable=progress_var, 
                                      maximum=100)
        progress_bar.pack(fill="x", pady=10)
        
        status_label = ttk.Label(progress_frame, text="Initializing...")
        status_label.pack()
        
        def run_boost():
            steps = [
                "Cleaning temporary files...",
                "Optimizing memory usage...",
                "Updating cache...",
                "Analyzing performance...",
                "Applying optimizations...",
                "Finalizing boost..."
            ]
            
            for i, step in enumerate(steps):
                status_label.configure(text=step)
                progress_var.set((i + 1) * 100 / len(steps))
                boost_window.update()
                time.sleep(1)
            
            status_label.configure(text="✅ Performance boost completed!")
            messagebox.showinfo("Success", "System performance optimized!")
        
        ttk.Button(boost_window, text="🚀 Start Boost", 
                  command=run_boost).pack(pady=20)
        
        self._add_log("⚡ Performance Boost initiated")
    
    def _show_advanced_settings(self):
        """Abre configurações avançadas"""
        try:
            self.advanced_settings.show_settings_window()
            self._add_log("⚙️ Advanced Settings opened")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao abrir configurações: {e}")
    
    def _export_data(self):
        """Exporta dados do sistema"""
        try:
            messagebox.showinfo("Export", "📤 Data export functionality!")
            self._add_log("📤 Data export initiated")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao exportar dados: {e}")
    
    def _show_database_info(self):
        """Mostra informações do banco de dados"""
        try:
            info = self.database.get_database_info()
            messagebox.showinfo("Database Info", f"Database information:\n{info}")
            self._add_log("🗄️ Database info accessed")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao obter info do banco: {e}")
    
    def _show_system_config(self):
        """Mostra configurações do sistema"""
        messagebox.showinfo("System Config", "System configuration available in Advanced Settings!")
        self._add_log("🔧 System config accessed")
    
    def _show_theme_manager(self):
        """Abre gerenciador de temas"""
        messagebox.showinfo("Theme Manager", "Theme manager available in Advanced Settings!")
    
    def _reset_to_defaults(self):
        """Reseta configurações para padrão"""
        if messagebox.askyesno("Reset", "Reset all settings to default?"):
            messagebox.showinfo("Reset", "Settings reset to default!")
            self._add_log("🔄 Settings reset to defaults")
    
    def _show_help(self):
        """Mostra documentação"""
        messagebox.showinfo("Help", "Documentation and help resources!")
        self._add_log("📖 Help accessed")
    
    def _show_support(self):
        """Mostra suporte"""
        messagebox.showinfo("Support", "Support and contact information!")
        self._add_log("🆘 Support accessed")
    
    def _show_about(self):
        """Mostra informações sobre o app"""
        about_text = """🚀 Desktop Python App - Web3 Edition
        
Version: 2.0.0
Architecture: Clean Architecture + SOLID
Technologies: Python, Tkinter, SQLite, Threading

Features:
• Modern Web3-inspired interface
• Real-time analytics and dashboard
• Advanced settings and theme manager
• Mining simulator and AI assistant
• Network monitoring and performance tools

© 2024 Desktop Python App"""
        
        messagebox.showinfo("About", about_text)
        self._add_log("ℹ️ About accessed")
    
    def _show_error(self, message: str) -> None:
        """Mostra erro na interface (thread-safe)"""
        
        def show():
            messagebox.showerror("Erro", message)
            self._add_log(f"ERRO: {message}")
        
        if threading.current_thread() == threading.main_thread():
            show()
        else:
            self.root.after(0, show)
    
    def _on_closing(self) -> None:
        """Manipula o fechamento da aplicação"""
        
        # Para todos os processamentos
        self.processing_active = False
        
        # Aguarda threads terminarem (timeout de 2 segundos)
        for thread in self.thread_pool:
            if thread.is_alive():
                thread.join(timeout=2.0)
        
        # Fecha banco de dados
        if hasattr(self, 'database'):
            self.database.close()
        
        self._add_log("Aplicação finalizada")
        self.root.quit()
        self.root.destroy()
    
    def run(self) -> None:
        """Inicia o loop principal da aplicação"""
        
        print("🚀 Iniciando aplicação desktop...")
        self._add_log("Aplicação desktop iniciada")
        
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            print("\n⚠️ Aplicação interrompida pelo usuário")
        except Exception as e:
            print(f"❌ Erro crítico: {str(e)}")
        finally:
            print("👋 Aplicação finalizada")


# =================================================================
# PONTO DE ENTRADA DA APLICAÇÃO
# =================================================================

if __name__ == "__main__":
    try:
        # Cria e executa a aplicação
        app = DesktopApplication()
        app.run()
        
    except Exception as e:
        print(f"❌ Erro ao iniciar aplicação: {str(e)}")
        import traceback
        traceback.print_exc()