"""
JANELA DE GERENCIAMENTO DE USUÁRIOS
====================================

Interface gráfica para gerenciar usuários usando Tkinter.
Implementa padrão MVVM para separação de responsabilidades.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Optional
import threading

# Assumindo que as classes de domínio já existem
# from src.domain.user_entity import User, CreateUserRequest, UpdateUserRequest
# from src.core.application_service import ApplicationService


class UserWindow:
    """
    Janela modal para gerenciamento de usuários.
    
    Responsabilidades:
    - Interface de CRUD de usuários
    - Validação de entrada de dados
    - Comunicação com serviços de aplicação
    - Atualização assíncrona da interface
    """
    
    def __init__(self, parent, app_service):
        """
        Inicializa a janela de usuários.
        
        Args:
            parent: Janela pai (Tkinter root)
            app_service: Serviço de aplicação para lógica de negócio
        """
        self.parent = parent
        self.app_service = app_service
        self.window = None
        
        # Variáveis da interface
        self.users_data = []
        self.selected_user = None
    
    def show(self) -> None:
        """Exibe a janela modal de usuários"""
        
        # Cria janela modal
        self.window = tk.Toplevel(self.parent)
        self.window.title("👥 Gerenciamento de Usuários")
        self.window.geometry("1000x700")
        self.window.minsize(800, 600)
        
        # Configuração modal
        self.window.transient(self.parent)
        self.window.grab_set()
        
        # Centraliza a janela
        self._center_window()
        
        # Configuração da interface
        self._setup_user_interface()
        
        # Carrega dados iniciais
        self._load_users_async()
        
        # Foco na janela
        self.window.focus_set()
    
    def _center_window(self) -> None:
        """Centraliza a janela na tela"""
        
        self.window.update_idletasks()
        
        # Dimensões da janela
        window_width = self.window.winfo_width()
        window_height = self.window.winfo_height()
        
        # Dimensões da tela
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        
        # Calcula posição central
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        
        self.window.geometry(f"{window_width}x{window_height}+{x}+{y}")
    
    def _setup_user_interface(self) -> None:
        """Configura a interface da janela de usuários"""
        
        # Container principal com padding
        main_frame = ttk.Frame(self.window, padding="15")
        main_frame.pack(fill="both", expand=True)
        
        # Configuração do grid
        main_frame.grid_rowconfigure(1, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)
        
        # Cabeçalho
        self._create_header(main_frame)
        
        # Área principal dividida
        self._create_main_content(main_frame)
        
        # Botões de ação
        self._create_action_buttons(main_frame)
    
    def _create_header(self, parent) -> None:
        """Cria o cabeçalho da janela"""
        
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
        header_frame.grid_columnconfigure(1, weight=1)
        
        # Título
        title_label = ttk.Label(
            header_frame,
            text="👥 Gerenciamento de Usuários",
            font=("Segoe UI", 16, "bold")
        )
        title_label.grid(row=0, column=0, sticky="w")
        
        # Botão de atualizar
        refresh_btn = ttk.Button(
            header_frame,
            text="🔄 Atualizar",
            command=self._load_users_async
        )
        refresh_btn.grid(row=0, column=2, sticky="e")
    
    def _create_main_content(self, parent) -> None:
        """Cria o conteúdo principal dividido em painéis"""
        
        # PanedWindow para divisão ajustável
        paned_window = ttk.PanedWindow(parent, orient="horizontal")
        paned_window.grid(row=1, column=0, sticky="nsew", pady=(0, 20))
        
        # Painel esquerdo: Lista de usuários
        self._create_users_list_panel(paned_window)
        
        # Painel direito: Formulário
        self._create_user_form_panel(paned_window)
    
    def _create_users_list_panel(self, parent) -> None:
        """Cria o painel da lista de usuários"""
        
        # Frame da lista
        list_frame = ttk.Frame(parent, padding="10")
        list_frame.pack(fill="both", expand=True)
        
        # Título da lista
        list_title = ttk.Label(
            list_frame,
            text="📋 Lista de Usuários",
            font=("Segoe UI", 12, "bold")
        )
        list_title.pack(anchor="w", pady=(0, 10))
        
        # Barra de pesquisa
        search_frame = ttk.Frame(list_frame)
        search_frame.pack(fill="x", pady=(0, 10))
        
        ttk.Label(search_frame, text="🔍 Buscar:").pack(side="left", padx=(0, 5))
        
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var)
        search_entry.pack(side="left", fill="x", expand=True, padx=(0, 5))
        search_entry.bind("<KeyRelease>", self._filter_users)
        
        search_btn = ttk.Button(
            search_frame,
            text="🔍",
            width=3,
            command=self._filter_users
        )
        search_btn.pack(side="right")
        
        # TreeView para lista de usuários
        tree_frame = ttk.Frame(list_frame)
        tree_frame.pack(fill="both", expand=True)
        
        # Configuração das colunas
        columns = ("ID", "Nome", "Email", "Status")
        self.users_tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            selectmode="extended"
        )
        
        # Configuração dos cabeçalhos
        column_widths = {"ID": 60, "Nome": 150, "Email": 200, "Status": 80}
        for col in columns:
            self.users_tree.heading(col, text=col, anchor="w")
            self.users_tree.column(col, width=column_widths.get(col, 100), anchor="w")
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.users_tree.yview)
        h_scrollbar = ttk.Scrollbar(tree_frame, orient="horizontal", command=self.users_tree.xview)
        
        self.users_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Layout da TreeView
        self.users_tree.grid(row=0, column=0, sticky="nsew")
        v_scrollbar.grid(row=0, column=1, sticky="ns")
        h_scrollbar.grid(row=1, column=0, sticky="ew")
        
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        # Eventos da TreeView
        self.users_tree.bind("<<TreeviewSelect>>", self._on_user_select)
        self.users_tree.bind("<Double-1>", self._on_user_double_click)
        
        # Adiciona painel à PanedWindow
        parent.add(list_frame, weight=2)
    
    def _create_user_form_panel(self, parent) -> None:
        """Cria o painel do formulário de usuário"""
        
        # Frame do formulário
        form_frame = ttk.Frame(parent, padding="10")
        form_frame.pack(fill="both", expand=True)
        
        # Título do formulário
        form_title = ttk.Label(
            form_frame,
            text="📝 Formulário de Usuário",
            font=("Segoe UI", 12, "bold")
        )
        form_title.pack(anchor="w", pady=(0, 20))
        
        # Campos do formulário
        fields_frame = ttk.Frame(form_frame)
        fields_frame.pack(fill="x", pady=(0, 20))
        
        # Campo ID (readonly)
        ttk.Label(fields_frame, text="ID:").grid(row=0, column=0, sticky="w", pady=5)
        self.id_var = tk.StringVar()
        id_entry = ttk.Entry(fields_frame, textvariable=self.id_var, state="readonly", width=30)
        id_entry.grid(row=0, column=1, sticky="ew", padx=(10, 0), pady=5)
        
        # Campo Nome
        ttk.Label(fields_frame, text="Nome: *").grid(row=1, column=0, sticky="w", pady=5)
        self.name_var = tk.StringVar()
        name_entry = ttk.Entry(fields_frame, textvariable=self.name_var, width=30)
        name_entry.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=5)
        
        # Campo Email
        ttk.Label(fields_frame, text="Email: *").grid(row=2, column=0, sticky="w", pady=5)
        self.email_var = tk.StringVar()
        email_entry = ttk.Entry(fields_frame, textvariable=self.email_var, width=30)
        email_entry.grid(row=2, column=1, sticky="ew", padx=(10, 0), pady=5)
        
        # Campo Senha (apenas para novo usuário)
        ttk.Label(fields_frame, text="Senha:").grid(row=3, column=0, sticky="w", pady=5)
        self.password_var = tk.StringVar()
        password_entry = ttk.Entry(fields_frame, textvariable=self.password_var, show="*", width=30)
        password_entry.grid(row=3, column=1, sticky="ew", padx=(10, 0), pady=5)
        
        # Campo Role
        ttk.Label(fields_frame, text="Role:").grid(row=4, column=0, sticky="w", pady=5)
        self.role_var = tk.StringVar()
        role_combo = ttk.Combobox(
            fields_frame,
            textvariable=self.role_var,
            values=["USER", "ADMIN", "MODERATOR"],
            state="readonly",
            width=27
        )
        role_combo.grid(row=4, column=1, sticky="ew", padx=(10, 0), pady=5)
        role_combo.set("USER")
        
        # Campo Status
        ttk.Label(fields_frame, text="Status:").grid(row=5, column=0, sticky="w", pady=5)
        self.status_var = tk.StringVar()
        status_combo = ttk.Combobox(
            fields_frame,
            textvariable=self.status_var,
            values=["ACTIVE", "INACTIVE", "SUSPENDED"],
            state="readonly",
            width=27
        )
        status_combo.grid(row=5, column=1, sticky="ew", padx=(10, 0), pady=5)
        status_combo.set("ACTIVE")
        
        # Configuração do grid
        fields_frame.grid_columnconfigure(1, weight=1)
        
        # Botões do formulário
        form_buttons = ttk.Frame(form_frame)
        form_buttons.pack(fill="x", pady=(0, 20))
        
        self.btn_new = ttk.Button(
            form_buttons,
            text="➕ Novo",
            command=self._new_user
        )
        self.btn_new.pack(side="left", padx=(0, 10))
        
        self.btn_save = ttk.Button(
            form_buttons,
            text="💾 Salvar",
            command=self._save_user
        )
        self.btn_save.pack(side="left", padx=(0, 10))
        
        self.btn_delete = ttk.Button(
            form_buttons,
            text="🗑️ Excluir",
            command=self._delete_user
        )
        self.btn_delete.pack(side="left")
        
        # Frame para informações
        info_frame = ttk.LabelFrame(form_frame, text="ℹ️ Informações", padding="10")
        info_frame.pack(fill="both", expand=True)
        
        self.info_text = tk.Text(
            info_frame,
            height=8,
            wrap="word",
            state="disabled",
            font=("Consolas", 9)
        )
        self.info_text.pack(fill="both", expand=True)
        
        # Adiciona painel à PanedWindow
        parent.add(form_frame, weight=1)
    
    def _create_action_buttons(self, parent) -> None:
        """Cria os botões de ação da janela"""
        
        buttons_frame = ttk.Frame(parent)
        buttons_frame.grid(row=2, column=0, sticky="ew")
        buttons_frame.grid_columnconfigure(0, weight=1)
        
        # Botões alinhados à direita
        right_buttons = ttk.Frame(buttons_frame)
        right_buttons.grid(row=0, column=1, sticky="e")
        
        ttk.Button(
            right_buttons,
            text="📊 Relatório",
            command=self._generate_report
        ).pack(side="left", padx=(0, 10))
        
        ttk.Button(
            right_buttons,
            text="❌ Fechar",
            command=self._close_window
        ).pack(side="left")
    
    # =================================================================
    # MÉTODOS DE CONTROLE DE DADOS
    # =================================================================
    
    def _load_users_async(self) -> None:
        """Carrega usuários de forma assíncrona"""
        
        def load_data():
            try:
                # Simula carregamento de dados
                # Na implementação real, usaria self.app_service
                import time
                time.sleep(0.5)  # Simula latência
                
                # Dados simulados
                mock_users = [
                    {"id": 1, "nome": "João Silva", "email": "joao@email.com", "status": "ACTIVE"},
                    {"id": 2, "nome": "Maria Santos", "email": "maria@email.com", "status": "ACTIVE"},
                    {"id": 3, "nome": "Pedro Costa", "email": "pedro@email.com", "status": "INACTIVE"},
                ]
                
                # Atualiza interface na thread principal
                self.window.after(0, lambda: self._populate_users_list(mock_users))
                
            except Exception as e:
                self.window.after(0, lambda: self._show_error(f"Erro ao carregar usuários: {str(e)}"))
        
        # Executa em thread separada
        thread = threading.Thread(target=load_data, daemon=True)
        thread.start()
        
        # Atualiza status
        self._add_info("Carregando usuários...")
    
    def _populate_users_list(self, users: List[dict]) -> None:
        """Popula a lista de usuários na interface"""
        
        # Limpa lista atual
        for item in self.users_tree.get_children():
            self.users_tree.delete(item)
        
        # Adiciona usuários
        self.users_data = users
        for user in users:
            self.users_tree.insert("", "end", values=(
                user["id"],
                user["nome"],
                user["email"],
                user["status"]
            ))
        
        self._add_info(f"✅ {len(users)} usuário(s) carregado(s)")
    
    def _filter_users(self, event=None) -> None:
        """Filtra usuários baseado na pesquisa"""
        
        search_term = self.search_var.get().lower()
        
        # Limpa lista
        for item in self.users_tree.get_children():
            self.users_tree.delete(item)
        
        # Adiciona usuários filtrados
        filtered_users = [
            user for user in self.users_data
            if search_term in user["nome"].lower() or search_term in user["email"].lower()
        ]
        
        for user in filtered_users:
            self.users_tree.insert("", "end", values=(
                user["id"],
                user["nome"],
                user["email"],
                user["status"]
            ))
        
        self._add_info(f"🔍 {len(filtered_users)} usuário(s) encontrado(s)")
    
    # =================================================================
    # MÉTODOS DE EVENTOS
    # =================================================================
    
    def _on_user_select(self, event) -> None:
        """Manipula seleção de usuário na lista"""
        
        selection = self.users_tree.selection()
        if selection:
            item = self.users_tree.item(selection[0])
            values = item["values"]
            
            # Popula formulário
            self.id_var.set(values[0])
            self.name_var.set(values[1])
            self.email_var.set(values[2])
            self.status_var.set(values[3])
            self.role_var.set("USER")  # Default
            self.password_var.set("")  # Limpa senha
            
            self.selected_user = {
                "id": values[0],
                "nome": values[1],
                "email": values[2],
                "status": values[3]
            }
            
            self._add_info(f"📋 Usuário selecionado: {values[1]}")
    
    def _on_user_double_click(self, event) -> None:
        """Manipula duplo clique em usuário"""
        
        if self.selected_user:
            self._add_info(f"✏️ Editando usuário: {self.selected_user['nome']}")
    
    def _new_user(self) -> None:
        """Prepara formulário para novo usuário"""
        
        # Limpa formulário
        self.id_var.set("")
        self.name_var.set("")
        self.email_var.set("")
        self.password_var.set("")
        self.role_var.set("USER")
        self.status_var.set("ACTIVE")
        
        self.selected_user = None
        
        # Limpa seleção da lista
        self.users_tree.selection_remove(self.users_tree.selection())
        
        self._add_info("➕ Formulário preparado para novo usuário")
    
    def _save_user(self) -> None:
        """Salva usuário (novo ou edição)"""
        
        # Validação básica
        if not self.name_var.get().strip():
            messagebox.showerror("Erro", "Nome é obrigatório!")
            return
        
        if not self.email_var.get().strip():
            messagebox.showerror("Erro", "Email é obrigatório!")
            return
        
        # Simula salvamento
        def save_async():
            try:
                import time
                time.sleep(0.3)  # Simula processamento
                
                # Atualiza interface
                self.window.after(0, lambda: self._add_info("💾 Usuário salvo com sucesso!"))
                self.window.after(0, self._load_users_async)
                
            except Exception as e:
                self.window.after(0, lambda: self._show_error(f"Erro ao salvar: {str(e)}"))
        
        thread = threading.Thread(target=save_async, daemon=True)
        thread.start()
        
        action = "editado" if self.selected_user else "criado"
        self._add_info(f"💾 Salvando usuário {action}...")
    
    def _delete_user(self) -> None:
        """Exclui usuário selecionado"""
        
        if not self.selected_user:
            messagebox.showwarning("Aviso", "Selecione um usuário para excluir!")
            return
        
        # Confirmação
        result = messagebox.askyesno(
            "Confirmar Exclusão",
            f"Deseja realmente excluir o usuário '{self.selected_user['nome']}'?"
        )
        
        if result:
            # Simula exclusão
            def delete_async():
                try:
                    import time
                    time.sleep(0.2)
                    
                    self.window.after(0, lambda: self._add_info("🗑️ Usuário excluído com sucesso!"))
                    self.window.after(0, self._load_users_async)
                    self.window.after(0, self._new_user)
                    
                except Exception as e:
                    self.window.after(0, lambda: self._show_error(f"Erro ao excluir: {str(e)}"))
            
            thread = threading.Thread(target=delete_async, daemon=True)
            thread.start()
            
            self._add_info(f"🗑️ Excluindo usuário: {self.selected_user['nome']}...")
    
    def _generate_report(self) -> None:
        """Gera relatório de usuários"""
        
        messagebox.showinfo("Relatório", "Funcionalidade de relatório será implementada!")
        self._add_info("📊 Relatório solicitado")
    
    def _close_window(self) -> None:
        """Fecha a janela"""
        
        self.window.destroy()
    
    # =================================================================
    # MÉTODOS UTILITÁRIOS
    # =================================================================
    
    def _add_info(self, message: str) -> None:
        """Adiciona informação à área de informações"""
        
        from datetime import datetime
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        info_message = f"[{timestamp}] {message}\n"
        
        self.info_text.configure(state="normal")
        self.info_text.insert(tk.END, info_message)
        self.info_text.see(tk.END)
        self.info_text.configure(state="disabled")
    
    def _show_error(self, message: str) -> None:
        """Mostra erro na interface"""
        
        messagebox.showerror("Erro", message)
        self._add_info(f"❌ ERRO: {message}")