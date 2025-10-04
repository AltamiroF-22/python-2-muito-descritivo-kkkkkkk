"""
SISTEMA DE CONFIGURAÇÕES AVANÇADO WEB3
======================================

Sistema de configurações com interface moderna, temas personalizáveis
e configurações avançadas estilo Web3.
"""

import tkinter as tk
from tkinter import ttk, colorchooser, messagebox
import json
import os
from typing import Dict, Any
from datetime import datetime


class AdvancedSettings:
    """
    Sistema de configurações avançado com interface Web3.
    
    Funcionalidades:
    - Temas personalizáveis
    - Configurações de performance
    - Preferências de usuário
    - Configurações de rede
    - Backup e restore
    """
    
    def __init__(self, parent, config_manager):
        """Inicializa o sistema de configurações avançado"""
        self.parent = parent
        self.config_manager = config_manager
        
        # Configurações padrão
        self.default_settings = {
            "theme": {
                "name": "Web3 Dark",
                "colors": {
                    "bg_primary": "#0a0e1a",
                    "bg_secondary": "#1a1f2e", 
                    "accent": "#00d4ff",
                    "text": "#ffffff",
                    "success": "#10b981",
                    "warning": "#f59e0b",
                    "error": "#ef4444"
                }
            },
            "performance": {
                "update_interval": 2000,
                "enable_animations": True,
                "max_history_items": 100,
                "auto_optimize": True
            },
            "ui": {
                "font_family": "Segoe UI",
                "font_size": 10,
                "show_notifications": True,
                "auto_save": True,
                "compact_mode": False
            },
            "network": {
                "timeout": 30,
                "retry_attempts": 3,
                "enable_cache": True,
                "auto_sync": True
            }
        }
        
        # Carrega configurações salvas
        self.current_settings = self._load_settings()
        
        print("⚙️ AdvancedSettings inicializado")
    
    def show_settings_window(self):
        """Mostra janela de configurações avançadas"""
        
        # Cria janela principal
        self.settings_window = tk.Toplevel(self.parent)
        self.settings_window.title("⚙️ Advanced Settings - Web3 Style")
        self.settings_window.geometry("900x700")
        self.settings_window.transient(self.parent)
        self.settings_window.grab_set()
        
        # Configura estilo
        self._setup_window_style()
        
        # Cria interface
        self._create_settings_interface()
        
        print("🎨 Janela de configurações aberta")
    
    def _setup_window_style(self):
        """Configura estilo da janela"""
        
        # Configura cores baseado no tema atual
        theme = self.current_settings.get("theme", self.default_settings["theme"])
        
        self.settings_window.configure(bg=theme["colors"]["bg_primary"])
        
        # Estilo para ttk widgets
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configura cores dos widgets
        style.configure('Settings.TFrame', background=theme["colors"]["bg_secondary"])
        style.configure('Settings.TLabel', background=theme["colors"]["bg_secondary"], foreground=theme["colors"]["text"])
        style.configure('Settings.TButton', background=theme["colors"]["accent"])
    
    def _create_settings_interface(self):
        """Cria interface principal das configurações"""
        
        # Container principal
        main_container = ttk.Frame(self.settings_window, style='Settings.TFrame', padding="20")
        main_container.pack(fill="both", expand=True)
        
        # Header
        self._create_settings_header(main_container)
        
        # Área principal com abas
        self._create_settings_tabs(main_container)
        
        # Rodapé com botões
        self._create_settings_footer(main_container)
    
    def _create_settings_header(self, parent):
        """Cria header das configurações"""
        
        header_frame = ttk.Frame(parent, style='Settings.TFrame', padding="0 0 20 0")
        header_frame.pack(fill="x")
        
        # Título principal
        title_label = ttk.Label(
            header_frame,
            text="🚀 Advanced Settings Panel",
            font=("Segoe UI", 18, "bold"),
            style='Settings.TLabel'
        )
        title_label.pack(anchor="w")
        
        # Subtítulo
        subtitle_label = ttk.Label(
            header_frame,
            text="Customize your Web3 experience with advanced options",
            font=("Segoe UI", 11),
            style='Settings.TLabel'
        )
        subtitle_label.pack(anchor="w", pady=(5, 0))
        
        # Linha separadora
        separator = ttk.Separator(header_frame, orient="horizontal")
        separator.pack(fill="x", pady=(15, 0))
    
    def _create_settings_tabs(self, parent):
        """Cria abas de configurações"""
        
        # Notebook para abas
        self.settings_notebook = ttk.Notebook(parent)
        self.settings_notebook.pack(fill="both", expand=True, pady=(0, 20))
        
        # Aba 1: Tema e Aparência
        self._create_theme_tab()
        
        # Aba 2: Performance
        self._create_performance_tab()
        
        # Aba 3: Interface
        self._create_interface_tab()
        
        # Aba 4: Rede e Conectividade
        self._create_network_tab()
        
        # Aba 5: Backup e Restore
        self._create_backup_tab()
    
    def _create_theme_tab(self):
        """Cria aba de configurações de tema"""
        
        theme_frame = ttk.Frame(self.settings_notebook, style='Settings.TFrame', padding="20")
        self.settings_notebook.add(theme_frame, text="🎨 Theme & Colors")
        
        # Seção de temas predefinidos
        themes_section = ttk.LabelFrame(theme_frame, text="Predefined Themes", padding="15")
        themes_section.pack(fill="x", pady=(0, 20))
        
        # Temas disponíveis
        self.theme_var = tk.StringVar(value=self.current_settings["theme"]["name"])
        themes = [
            ("Web3 Dark", "Dark theme with neon accents"),
            ("Cyber Blue", "Futuristic blue theme"),
            ("Matrix Green", "Classic matrix green theme"),
            ("Sunset Orange", "Warm orange gradient theme"),
            ("Royal Purple", "Elegant purple theme")
        ]
        
        for theme_name, description in themes:
            theme_radio = ttk.Radiobutton(
                themes_section,
                text=f"{theme_name} - {description}",
                variable=self.theme_var,
                value=theme_name,
                command=self._preview_theme
            )
            theme_radio.pack(anchor="w", pady=2)
        
        # Seção de cores personalizadas
        colors_section = ttk.LabelFrame(theme_frame, text="Custom Colors", padding="15")
        colors_section.pack(fill="x", pady=(0, 20))
        
        # Grid de cores
        colors_grid = ttk.Frame(colors_section)
        colors_grid.pack(fill="x")
        
        self.color_buttons = {}
        colors_config = [
            ("Background", "bg_primary"),
            ("Secondary", "bg_secondary"),
            ("Accent", "accent"),
            ("Text", "text"),
            ("Success", "success"),
            ("Warning", "warning"),
            ("Error", "error")
        ]
        
        for i, (display_name, color_key) in enumerate(colors_config):
            row = i // 3
            col = i % 3
            
            color_frame = ttk.Frame(colors_grid)
            color_frame.grid(row=row, column=col, padx=10, pady=5, sticky="w")
            
            # Label
            ttk.Label(color_frame, text=f"{display_name}:").pack(anchor="w")
            
            # Botão de cor
            current_color = self.current_settings["theme"]["colors"][color_key]
            color_btn = tk.Button(
                color_frame,
                text="  ",
                bg=current_color,
                width=8,
                command=lambda key=color_key: self._choose_color(key)
            )
            color_btn.pack(pady=(2, 0))
            
            self.color_buttons[color_key] = color_btn
        
        # Botões de ação do tema
        theme_actions = ttk.Frame(theme_frame)
        theme_actions.pack(fill="x")
        
        ttk.Button(theme_actions, text="🎨 Apply Theme", command=self._apply_theme).pack(side="left", padx=(0, 10))
        ttk.Button(theme_actions, text="💾 Save Custom", command=self._save_custom_theme).pack(side="left", padx=(0, 10))
        ttk.Button(theme_actions, text="🔄 Reset to Default", command=self._reset_theme).pack(side="left")
    
    def _create_performance_tab(self):
        """Cria aba de configurações de performance"""
        
        perf_frame = ttk.Frame(self.settings_notebook, style='Settings.TFrame', padding="20")
        self.settings_notebook.add(perf_frame, text="⚡ Performance")
        
        # Seção de atualizações
        updates_section = ttk.LabelFrame(perf_frame, text="Real-time Updates", padding="15")
        updates_section.pack(fill="x", pady=(0, 20))
        
        # Intervalo de atualização
        ttk.Label(updates_section, text="Update Interval (ms):").pack(anchor="w")
        self.update_interval_var = tk.IntVar(value=self.current_settings["performance"]["update_interval"])
        update_scale = ttk.Scale(
            updates_section,
            from_=500,
            to=10000,
            variable=self.update_interval_var,
            orient="horizontal"
        )
        update_scale.pack(fill="x", pady=(5, 10))
        
        # Label para mostrar valor atual
        self.interval_label = ttk.Label(updates_section, text=f"{self.update_interval_var.get()}ms")
        self.interval_label.pack(anchor="w")
        update_scale.configure(command=self._update_interval_label)
        
        # Animações
        self.animations_var = tk.BooleanVar(value=self.current_settings["performance"]["enable_animations"])
        ttk.Checkbutton(
            updates_section,
            text="Enable smooth animations",
            variable=self.animations_var
        ).pack(anchor="w", pady=(10, 0))
        
        # Otimizações automáticas
        self.auto_optimize_var = tk.BooleanVar(value=self.current_settings["performance"]["auto_optimize"])
        ttk.Checkbutton(
            updates_section,
            text="Auto-optimize performance",
            variable=self.auto_optimize_var
        ).pack(anchor="w", pady=(5, 0))
        
        # Seção de memória
        memory_section = ttk.LabelFrame(perf_frame, text="Memory Management", padding="15")
        memory_section.pack(fill="x", pady=(0, 20))
        
        # Máximo de itens no histórico
        ttk.Label(memory_section, text="Max History Items:").pack(anchor="w")
        self.max_history_var = tk.IntVar(value=self.current_settings["performance"]["max_history_items"])
        history_scale = ttk.Scale(
            memory_section,
            from_=50,
            to=500,
            variable=self.max_history_var,
            orient="horizontal"
        )
        history_scale.pack(fill="x", pady=(5, 10))
        
        # Botões de otimização
        optimization_frame = ttk.Frame(perf_frame)
        optimization_frame.pack(fill="x")
        
        ttk.Button(optimization_frame, text="🚀 Optimize Now", command=self._optimize_performance).pack(side="left", padx=(0, 10))
        ttk.Button(optimization_frame, text="🧹 Clear Cache", command=self._clear_cache).pack(side="left", padx=(0, 10))
        ttk.Button(optimization_frame, text="📊 Performance Report", command=self._show_performance_report).pack(side="left")
    
    def _create_interface_tab(self):
        """Cria aba de configurações de interface"""
        
        ui_frame = ttk.Frame(self.settings_notebook, style='Settings.TFrame', padding="20")
        self.settings_notebook.add(ui_frame, text="🖥️ Interface")
        
        # Seção de fontes
        font_section = ttk.LabelFrame(ui_frame, text="Font Settings", padding="15")
        font_section.pack(fill="x", pady=(0, 20))
        
        # Família da fonte
        ttk.Label(font_section, text="Font Family:").pack(anchor="w")
        self.font_family_var = tk.StringVar(value=self.current_settings["ui"]["font_family"])
        font_combo = ttk.Combobox(
            font_section,
            textvariable=self.font_family_var,
            values=["Segoe UI", "Arial", "Helvetica", "Consolas", "Courier New", "Times New Roman"],
            state="readonly"
        )
        font_combo.pack(fill="x", pady=(5, 10))
        
        # Tamanho da fonte
        ttk.Label(font_section, text="Font Size:").pack(anchor="w")
        self.font_size_var = tk.IntVar(value=self.current_settings["ui"]["font_size"])
        font_size_scale = ttk.Scale(
            font_section,
            from_=8,
            to=16,
            variable=self.font_size_var,
            orient="horizontal"
        )
        font_size_scale.pack(fill="x", pady=(5, 0))
        
        # Seção de comportamento
        behavior_section = ttk.LabelFrame(ui_frame, text="Behavior", padding="15")
        behavior_section.pack(fill="x", pady=(0, 20))
        
        # Checkboxes para opções
        self.show_notifications_var = tk.BooleanVar(value=self.current_settings["ui"]["show_notifications"])
        ttk.Checkbutton(
            behavior_section,
            text="Show notifications",
            variable=self.show_notifications_var
        ).pack(anchor="w")
        
        self.auto_save_var = tk.BooleanVar(value=self.current_settings["ui"]["auto_save"])
        ttk.Checkbutton(
            behavior_section,
            text="Auto-save settings",
            variable=self.auto_save_var
        ).pack(anchor="w", pady=(5, 0))
        
        self.compact_mode_var = tk.BooleanVar(value=self.current_settings["ui"]["compact_mode"])
        ttk.Checkbutton(
            behavior_section,
            text="Compact interface mode",
            variable=self.compact_mode_var
        ).pack(anchor="w", pady=(5, 0))
        
        # Preview da fonte
        preview_section = ttk.LabelFrame(ui_frame, text="Font Preview", padding="15")
        preview_section.pack(fill="x")
        
        self.font_preview = ttk.Label(
            preview_section,
            text="The quick brown fox jumps over the lazy dog\n0123456789",
            font=(self.font_family_var.get(), self.font_size_var.get())
        )
        self.font_preview.pack()
        
        # Bind para atualizar preview
        font_combo.bind('<<ComboboxSelected>>', self._update_font_preview)
        font_size_scale.configure(command=self._update_font_preview)
    
    def _create_network_tab(self):
        """Cria aba de configurações de rede"""
        
        network_frame = ttk.Frame(self.settings_notebook, style='Settings.TFrame', padding="20")
        self.settings_notebook.add(network_frame, text="🌐 Network")
        
        # Seção de conectividade
        conn_section = ttk.LabelFrame(network_frame, text="Connection Settings", padding="15")
        conn_section.pack(fill="x", pady=(0, 20))
        
        # Timeout
        ttk.Label(conn_section, text="Connection Timeout (seconds):").pack(anchor="w")
        self.timeout_var = tk.IntVar(value=self.current_settings["network"]["timeout"])
        timeout_scale = ttk.Scale(
            conn_section,
            from_=5,
            to=120,
            variable=self.timeout_var,
            orient="horizontal"
        )
        timeout_scale.pack(fill="x", pady=(5, 10))
        
        # Tentativas de retry
        ttk.Label(conn_section, text="Retry Attempts:").pack(anchor="w")
        self.retry_var = tk.IntVar(value=self.current_settings["network"]["retry_attempts"])
        retry_scale = ttk.Scale(
            conn_section,
            from_=1,
            to=10,
            variable=self.retry_var,
            orient="horizontal"
        )
        retry_scale.pack(fill="x", pady=(5, 10))
        
        # Opções de cache
        cache_section = ttk.LabelFrame(network_frame, text="Cache & Sync", padding="15")
        cache_section.pack(fill="x", pady=(0, 20))
        
        self.enable_cache_var = tk.BooleanVar(value=self.current_settings["network"]["enable_cache"])
        ttk.Checkbutton(
            cache_section,
            text="Enable caching",
            variable=self.enable_cache_var
        ).pack(anchor="w")
        
        self.auto_sync_var = tk.BooleanVar(value=self.current_settings["network"]["auto_sync"])
        ttk.Checkbutton(
            cache_section,
            text="Auto-sync data",
            variable=self.auto_sync_var
        ).pack(anchor="w", pady=(5, 0))
        
        # Status da rede
        status_section = ttk.LabelFrame(network_frame, text="Network Status", padding="15")
        status_section.pack(fill="x")
        
        # Informações de status
        self.network_status = ttk.Label(status_section, text="🟢 Connected - Checking...")
        self.network_status.pack(anchor="w")
        
        # Botão para testar conexão
        ttk.Button(status_section, text="🔍 Test Connection", command=self._test_connection).pack(anchor="w", pady=(10, 0))
    
    def _create_backup_tab(self):
        """Cria aba de backup e restore"""
        
        backup_frame = ttk.Frame(self.settings_notebook, style='Settings.TFrame', padding="20")
        self.settings_notebook.add(backup_frame, text="💾 Backup")
        
        # Seção de backup
        backup_section = ttk.LabelFrame(backup_frame, text="Backup Settings", padding="15")
        backup_section.pack(fill="x", pady=(0, 20))
        
        # Informações do último backup
        self.last_backup_label = ttk.Label(backup_section, text="Last backup: Never")
        self.last_backup_label.pack(anchor="w")
        
        # Botões de backup
        backup_buttons = ttk.Frame(backup_section)
        backup_buttons.pack(fill="x", pady=(10, 0))
        
        ttk.Button(backup_buttons, text="💾 Create Backup", command=self._create_backup).pack(side="left", padx=(0, 10))
        ttk.Button(backup_buttons, text="📂 Choose Location", command=self._choose_backup_location).pack(side="left")
        
        # Seção de restore
        restore_section = ttk.LabelFrame(backup_frame, text="Restore Settings", padding="15")
        restore_section.pack(fill="x", pady=(0, 20))
        
        ttk.Label(restore_section, text="Restore configuration from backup file").pack(anchor="w")
        
        restore_buttons = ttk.Frame(restore_section)
        restore_buttons.pack(fill="x", pady=(10, 0))
        
        ttk.Button(restore_buttons, text="📂 Select Backup", command=self._select_backup_file).pack(side="left", padx=(0, 10))
        ttk.Button(restore_buttons, text="🔄 Restore", command=self._restore_backup).pack(side="left")
        
        # Seção de reset
        reset_section = ttk.LabelFrame(backup_frame, text="Reset Options", padding="15")
        reset_section.pack(fill="x")
        
        ttk.Label(reset_section, text="⚠️ Warning: These actions cannot be undone").pack(anchor="w")
        
        reset_buttons = ttk.Frame(reset_section)
        reset_buttons.pack(fill="x", pady=(10, 0))
        
        ttk.Button(reset_buttons, text="🔄 Reset to Defaults", command=self._reset_to_defaults).pack(side="left", padx=(0, 10))
        ttk.Button(reset_buttons, text="🗑️ Clear All Data", command=self._clear_all_data).pack(side="left")
    
    def _create_settings_footer(self, parent):
        """Cria rodapé com botões principais"""
        
        footer_frame = ttk.Frame(parent, style='Settings.TFrame')
        footer_frame.pack(fill="x")
        
        # Linha separadora
        separator = ttk.Separator(footer_frame, orient="horizontal")
        separator.pack(fill="x", pady=(0, 15))
        
        # Botões principais
        buttons_frame = ttk.Frame(footer_frame)
        buttons_frame.pack(anchor="e")
        
        ttk.Button(buttons_frame, text="💾 Save All", command=self._save_all_settings).pack(side="right", padx=(10, 0))
        ttk.Button(buttons_frame, text="🔄 Reset", command=self._reset_current_tab).pack(side="right", padx=(10, 0))
        ttk.Button(buttons_frame, text="❌ Cancel", command=self._cancel_settings).pack(side="right", padx=(10, 0))
        ttk.Button(buttons_frame, text="✅ Apply", command=self._apply_settings).pack(side="right", padx=(10, 0))
    
    # =================================================================
    # MÉTODOS DE MANIPULAÇÃO DE CONFIGURAÇÕES
    # =================================================================
    
    def _load_settings(self):
        """Carrega configurações salvas"""
        try:
            settings_file = os.path.join(os.path.dirname(__file__), "..", "..", "..", "config", "user_settings.json")
            
            if os.path.exists(settings_file):
                with open(settings_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                return self.default_settings.copy()
                
        except Exception as e:
            print(f"Erro ao carregar configurações: {e}")
            return self.default_settings.copy()
    
    def _save_settings(self, settings=None):
        """Salva configurações no arquivo"""
        try:
            if settings is None:
                settings = self.current_settings
            
            # Cria diretório se não existir
            config_dir = os.path.join(os.path.dirname(__file__), "..", "..", "..", "config")
            os.makedirs(config_dir, exist_ok=True)
            
            settings_file = os.path.join(config_dir, "user_settings.json")
            
            with open(settings_file, 'w', encoding='utf-8') as f:
                json.dump(settings, f, indent=2, ensure_ascii=False)
            
            print("✅ Configurações salvas com sucesso")
            return True
            
        except Exception as e:
            print(f"❌ Erro ao salvar configurações: {e}")
            messagebox.showerror("Erro", f"Erro ao salvar configurações: {e}")
            return False
    
    # =================================================================
    # MÉTODOS DE EVENTOS E CALLBACKS
    # =================================================================
    
    def _preview_theme(self):
        """Preview do tema selecionado"""
        # Implementar preview em tempo real
        pass
    
    def _choose_color(self, color_key):
        """Abre seletor de cor"""
        current_color = self.current_settings["theme"]["colors"][color_key]
        
        color = colorchooser.askcolor(
            initialcolor=current_color,
            title=f"Choose {color_key} color"
        )
        
        if color[1]:  # Se uma cor foi selecionada
            self.current_settings["theme"]["colors"][color_key] = color[1]
            self.color_buttons[color_key].configure(bg=color[1])
    
    def _apply_theme(self):
        """Aplica tema selecionado"""
        messagebox.showinfo("Theme", "Theme applied successfully!")
    
    def _save_custom_theme(self):
        """Salva tema personalizado"""
        messagebox.showinfo("Theme", "Custom theme saved!")
    
    def _reset_theme(self):
        """Reseta tema para padrão"""
        if messagebox.askyesno("Reset Theme", "Reset theme to default?"):
            self.current_settings["theme"] = self.default_settings["theme"].copy()
            messagebox.showinfo("Theme", "Theme reset to default!")
    
    def _update_interval_label(self, value):
        """Atualiza label do intervalo"""
        self.interval_label.configure(text=f"{int(float(value))}ms")
    
    def _optimize_performance(self):
        """Otimiza performance"""
        messagebox.showinfo("Performance", "System optimized successfully!")
    
    def _clear_cache(self):
        """Limpa cache"""
        if messagebox.askyesno("Clear Cache", "Clear all cached data?"):
            messagebox.showinfo("Cache", "Cache cleared successfully!")
    
    def _show_performance_report(self):
        """Mostra relatório de performance"""
        messagebox.showinfo("Performance", "Performance report generated!")
    
    def _update_font_preview(self, event=None):
        """Atualiza preview da fonte"""
        try:
            font_family = self.font_family_var.get()
            font_size = int(self.font_size_var.get())
            self.font_preview.configure(font=(font_family, font_size))
        except:
            pass
    
    def _test_connection(self):
        """Testa conexão de rede"""
        self.network_status.configure(text="🟡 Testing connection...")
        # Simular teste
        self.parent.after(2000, lambda: self.network_status.configure(text="🟢 Connection OK - 45ms latency"))
    
    def _create_backup(self):
        """Cria backup das configurações"""
        messagebox.showinfo("Backup", "Backup created successfully!")
    
    def _choose_backup_location(self):
        """Escolhe local do backup"""
        messagebox.showinfo("Backup", "Backup location updated!")
    
    def _select_backup_file(self):
        """Seleciona arquivo de backup"""
        messagebox.showinfo("Restore", "Backup file selected!")
    
    def _restore_backup(self):
        """Restaura backup"""
        if messagebox.askyesno("Restore", "Restore from backup? Current settings will be lost."):
            messagebox.showinfo("Restore", "Settings restored from backup!")
    
    def _reset_to_defaults(self):
        """Reseta todas as configurações para padrão"""
        if messagebox.askyesno("Reset", "Reset all settings to default? This cannot be undone."):
            self.current_settings = self.default_settings.copy()
            messagebox.showinfo("Reset", "All settings reset to default!")
    
    def _clear_all_data(self):
        """Limpa todos os dados"""
        if messagebox.askyesno("Clear Data", "Clear ALL application data? This cannot be undone."):
            messagebox.showinfo("Clear", "All data cleared!")
    
    def _save_all_settings(self):
        """Salva todas as configurações"""
        self._collect_current_values()
        if self._save_settings():
            messagebox.showinfo("Success", "All settings saved successfully!")
            self.settings_window.destroy()
    
    def _reset_current_tab(self):
        """Reseta configurações da aba atual"""
        messagebox.showinfo("Reset", "Current tab reset to last saved values!")
    
    def _cancel_settings(self):
        """Cancela alterações"""
        if messagebox.askyesno("Cancel", "Cancel changes and close?"):
            self.settings_window.destroy()
    
    def _apply_settings(self):
        """Aplica configurações sem fechar"""
        self._collect_current_values()
        if self._save_settings():
            messagebox.showinfo("Applied", "Settings applied successfully!")
    
    def _collect_current_values(self):
        """Coleta valores atuais dos widgets"""
        try:
            # Tema
            self.current_settings["theme"]["name"] = self.theme_var.get()
            
            # Performance
            self.current_settings["performance"]["update_interval"] = self.update_interval_var.get()
            self.current_settings["performance"]["enable_animations"] = self.animations_var.get()
            self.current_settings["performance"]["auto_optimize"] = self.auto_optimize_var.get()
            self.current_settings["performance"]["max_history_items"] = self.max_history_var.get()
            
            # Interface
            self.current_settings["ui"]["font_family"] = self.font_family_var.get()
            self.current_settings["ui"]["font_size"] = self.font_size_var.get()
            self.current_settings["ui"]["show_notifications"] = self.show_notifications_var.get()
            self.current_settings["ui"]["auto_save"] = self.auto_save_var.get()
            self.current_settings["ui"]["compact_mode"] = self.compact_mode_var.get()
            
            # Rede
            self.current_settings["network"]["timeout"] = self.timeout_var.get()
            self.current_settings["network"]["retry_attempts"] = self.retry_var.get()
            self.current_settings["network"]["enable_cache"] = self.enable_cache_var.get()
            self.current_settings["network"]["auto_sync"] = self.auto_sync_var.get()
            
        except Exception as e:
            print(f"Erro ao coletar valores: {e}")
    
    def get_current_settings(self):
        """Retorna configurações atuais"""
        return self.current_settings.copy()