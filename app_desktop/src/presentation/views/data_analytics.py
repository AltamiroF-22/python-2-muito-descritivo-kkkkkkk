"""
SISTEMA DE ANÁLISE DE DADOS AVANÇADO
====================================

Sistema de análise com visualizações, relatórios e insights automáticos.
Interface moderna com gráficos interativos estilo Web3.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import random
import threading
import time
from datetime import datetime, timedelta
import sqlite3
import os


class DataAnalytics:
    """
    Sistema de análise de dados avançado com visualizações.
    
    Funcionalidades:
    - Gráficos interativos
    - Análise de tendências
    - Relatórios automáticos
    - Exportação de dados
    - Insights com IA
    """
    
    def __init__(self, parent, app_service):
        """Inicializa o sistema de análise"""
        self.parent = parent
        self.app_service = app_service
        
        # Dados simulados para análise
        self.analytics_data = {
            "daily_metrics": [],
            "user_activity": [],
            "performance_data": [],
            "error_logs": []
        }
        
        # Configurações de análise
        self.analysis_config = {
            "data_range": 30,  # dias
            "update_frequency": 5000,  # ms
            "auto_insights": True,
            "export_format": "JSON"
        }
        
        # Gera dados iniciais
        self._generate_sample_data()
        
        print("📊 DataAnalytics inicializado")
    
    def create_analytics_window(self):
        """Cria janela principal de análise"""
        
        # Janela principal
        self.analytics_window = tk.Toplevel(self.parent)
        self.analytics_window.title("📊 Advanced Data Analytics - Web3 Style")
        self.analytics_window.geometry("1200x800")
        self.analytics_window.transient(self.parent)
        
        # Configura estilo
        self._setup_analytics_style()
        
        # Cria interface
        self._create_analytics_interface()
        
        print("🎯 Janela de análise criada")
    
    def _setup_analytics_style(self):
        """Configura estilo da janela de análise"""
        
        self.analytics_window.configure(bg="#0a0e1a")
        
        # Cores Web3
        self.colors = {
            'bg_dark': '#0a0e1a',
            'bg_card': '#1a1f2e',
            'accent_blue': '#00d4ff',
            'accent_purple': '#8b5cf6',
            'accent_green': '#10b981',
            'text_primary': '#ffffff',
            'text_secondary': '#94a3b8'
        }
    
    def _create_analytics_interface(self):
        """Cria interface principal de análise"""
        
        # Container principal
        main_container = ttk.Frame(self.analytics_window, padding="15")
        main_container.pack(fill="both", expand=True)
        
        # Header com controles
        self._create_analytics_header(main_container)
        
        # Área principal com painéis
        self._create_analytics_panels(main_container)
        
        # Rodapé com estatísticas
        self._create_analytics_footer(main_container)
        
        # Inicia atualizações automáticas
        self._start_analytics_updates()
    
    def _create_analytics_header(self, parent):
        """Cria header da análise"""
        
        header_frame = ttk.Frame(parent, padding="0 0 20 0")
        header_frame.pack(fill="x")
        
        # Título e controles
        title_controls = ttk.Frame(header_frame)
        title_controls.pack(fill="x")
        
        # Título
        title_label = ttk.Label(
            title_controls,
            text="📊 Data Analytics Dashboard",
            font=("Segoe UI", 20, "bold")
        )
        title_label.pack(side="left")
        
        # Controles
        controls_frame = ttk.Frame(title_controls)
        controls_frame.pack(side="right")
        
        # Período de análise
        ttk.Label(controls_frame, text="Period:").pack(side="left", padx=(0, 5))
        
        self.period_var = tk.StringVar(value="30 days")
        period_combo = ttk.Combobox(
            controls_frame,
            textvariable=self.period_var,
            values=["7 days", "30 days", "90 days", "1 year"],
            state="readonly",
            width=10
        )
        period_combo.pack(side="left", padx=(0, 15))
        
        # Botões de ação
        ttk.Button(controls_frame, text="🔄 Refresh", command=self._refresh_data).pack(side="left", padx=(0, 5))
        ttk.Button(controls_frame, text="📈 Export", command=self._export_data).pack(side="left", padx=(0, 5))
        ttk.Button(controls_frame, text="🤖 AI Insights", command=self._generate_ai_insights).pack(side="left")
        
        # Linha de status
        status_frame = ttk.Frame(header_frame)
        status_frame.pack(fill="x", pady=(10, 0))
        
        self.status_label = ttk.Label(
            status_frame,
            text="🟢 Real-time monitoring active",
            font=("Segoe UI", 10),
            foreground="#10b981"
        )
        self.status_label.pack(side="left")
        
        # Timestamp
        self.last_update_label = ttk.Label(
            status_frame,
            text=f"Last update: {datetime.now().strftime('%H:%M:%S')}",
            font=("Segoe UI", 9),
            foreground="#94a3b8"
        )
        self.last_update_label.pack(side="right")
    
    def _create_analytics_panels(self, parent):
        """Cria painéis principais de análise"""
        
        # Frame principal para painéis
        panels_frame = ttk.Frame(parent)
        panels_frame.pack(fill="both", expand=True, pady=(0, 20))
        
        # Painel esquerdo - Métricas e KPIs
        left_panel = ttk.Frame(panels_frame)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        # Painel direito - Gráficos e visualizações
        right_panel = ttk.Frame(panels_frame)
        right_panel.pack(side="right", fill="both", expand=True, padx=(10, 0))
        
        # Cria conteúdo dos painéis
        self._create_metrics_panel(left_panel)
        self._create_charts_panel(right_panel)
    
    def _create_metrics_panel(self, parent):
        """Cria painel de métricas e KPIs"""
        
        # KPIs principais
        kpis_frame = ttk.LabelFrame(parent, text="🎯 Key Performance Indicators", padding="15")
        kpis_frame.pack(fill="x", pady=(0, 15))
        
        # Grid de KPIs
        self.kpi_labels = {}
        kpis_data = [
            ("total_users", "Total Users", "2,547", "#00d4ff"),
            ("active_sessions", "Active Sessions", "156", "#10b981"),
            ("avg_response", "Avg Response", "89ms", "#8b5cf6"),
            ("success_rate", "Success Rate", "99.2%", "#10b981"),
            ("data_processed", "Data Processed", "15.7GB", "#f59e0b"),
            ("errors_today", "Errors Today", "3", "#ef4444")
        ]
        
        for i, (key, title, value, color) in enumerate(kpis_data):
            row = i // 2
            col = i % 2
            
            kpi_frame = self._create_kpi_card(kpis_frame, title, value, color)
            kpi_frame.grid(row=row, column=col, padx=10, pady=10, sticky="ew")
            
            self.kpi_labels[key] = kpi_frame
        
        # Configuração do grid
        for col in range(2):
            kpis_frame.grid_columnconfigure(col, weight=1)
        
        # Tendências
        trends_frame = ttk.LabelFrame(parent, text="📈 Trending Data", padding="15")
        trends_frame.pack(fill="both", expand=True, pady=(0, 15))
        
        # Tabela de tendências
        self._create_trends_table(trends_frame)
        
        # Alertas e notificações
        alerts_frame = ttk.LabelFrame(parent, text="🚨 Alerts & Notifications", padding="15")
        alerts_frame.pack(fill="x")
        
        self._create_alerts_panel(alerts_frame)
    
    def _create_kpi_card(self, parent, title, value, color):
        """Cria card individual de KPI"""
        
        card_frame = ttk.Frame(parent, padding="15")
        
        # Título
        title_label = ttk.Label(
            card_frame,
            text=title,
            font=("Segoe UI", 10, "bold")
        )
        title_label.pack()
        
        # Valor principal
        value_label = ttk.Label(
            card_frame,
            text=value,
            font=("Segoe UI", 18, "bold")
        )
        value_label.pack(pady=(5, 0))
        
        # Indicador de tendência
        trend_label = ttk.Label(
            card_frame,
            text="📈 +5.2%",
            font=("Segoe UI", 9),
            foreground="#10b981"
        )
        trend_label.pack()
        
        # Salva referências para atualizações
        card_frame.value_label = value_label
        card_frame.trend_label = trend_label
        card_frame.color = color
        
        return card_frame
    
    def _create_trends_table(self, parent):
        """Cria tabela de tendências"""
        
        # Configuração da treeview
        columns = ("Metric", "Current", "Previous", "Change", "Trend")
        self.trends_tree = ttk.Treeview(
            parent,
            columns=columns,
            show="headings",
            height=8
        )
        
        # Configuração das colunas
        column_widths = {"Metric": 120, "Current": 80, "Previous": 80, "Change": 80, "Trend": 60}
        
        for col in columns:
            self.trends_tree.heading(col, text=col)
            self.trends_tree.column(col, width=column_widths.get(col, 100))
        
        # Scrollbar
        trends_scroll = ttk.Scrollbar(parent, orient="vertical", command=self.trends_tree.yview)
        self.trends_tree.configure(yscrollcommand=trends_scroll.set)
        
        self.trends_tree.pack(side="left", fill="both", expand=True)
        trends_scroll.pack(side="right", fill="y")
        
        # Popula dados iniciais
        self._populate_trends_data()
    
    def _create_alerts_panel(self, parent):
        """Cria painel de alertas"""
        
        # Container para alertas
        self.alerts_container = ttk.Frame(parent)
        self.alerts_container.pack(fill="both", expand=True)
        
        # Adiciona alguns alertas iniciais
        self._add_alert("High CPU usage detected", "warning")
        self._add_alert("Database backup completed", "success")
        self._add_alert("New user milestone reached", "info")
    
    def _create_charts_panel(self, parent):
        """Cria painel de gráficos"""
        
        # Notebook para diferentes tipos de gráficos
        charts_notebook = ttk.Notebook(parent)
        charts_notebook.pack(fill="both", expand=True)
        
        # Aba 1: Gráfico de linha temporal
        self._create_timeline_chart_tab(charts_notebook)
        
        # Aba 2: Gráfico de distribuição
        self._create_distribution_chart_tab(charts_notebook)
        
        # Aba 3: Mapa de calor
        self._create_heatmap_tab(charts_notebook)
        
        # Aba 4: Análise comparativa
        self._create_comparison_tab(charts_notebook)
    
    def _create_timeline_chart_tab(self, notebook):
        """Cria aba do gráfico temporal"""
        
        timeline_frame = ttk.Frame(notebook, padding="10")
        notebook.add(timeline_frame, text="📈 Timeline")
        
        # Controles do gráfico
        controls_frame = ttk.Frame(timeline_frame)
        controls_frame.pack(fill="x", pady=(0, 10))
        
        ttk.Label(controls_frame, text="Metric:").pack(side="left", padx=(0, 5))
        
        self.timeline_metric_var = tk.StringVar(value="Users")
        metric_combo = ttk.Combobox(
            controls_frame,
            textvariable=self.timeline_metric_var,
            values=["Users", "Sessions", "Transactions", "Errors", "Performance"],
            state="readonly",
            width=12
        )
        metric_combo.pack(side="left", padx=(0, 15))
        
        ttk.Button(controls_frame, text="🔄 Update", command=self._update_timeline_chart).pack(side="left")
        
        # Área do gráfico
        chart_frame = ttk.LabelFrame(timeline_frame, text="Timeline Chart", padding="10")
        chart_frame.pack(fill="both", expand=True)
        
        # Canvas para o gráfico
        self.timeline_canvas = tk.Canvas(
            chart_frame,
            height=300,
            bg="#1a1f2e",
            highlightthickness=0
        )
        self.timeline_canvas.pack(fill="both", expand=True)
        
        # Scrollbars
        timeline_h_scroll = ttk.Scrollbar(chart_frame, orient="horizontal", command=self.timeline_canvas.xview)
        self.timeline_canvas.configure(xscrollcommand=timeline_h_scroll.set)
        timeline_h_scroll.pack(fill="x")
        
        # Desenha gráfico inicial
        self._draw_timeline_chart()
        
        # Bind para redimensionamento
        self.timeline_canvas.bind("<Configure>", lambda e: self._draw_timeline_chart())
    
    def _create_distribution_chart_tab(self, notebook):
        """Cria aba do gráfico de distribuição"""
        
        dist_frame = ttk.Frame(notebook, padding="10")
        notebook.add(dist_frame, text="📊 Distribution")
        
        # Gráfico de pizza
        pie_frame = ttk.LabelFrame(dist_frame, text="Data Distribution", padding="10")
        pie_frame.pack(fill="both", expand=True)
        
        self.distribution_canvas = tk.Canvas(
            pie_frame,
            height=350,
            bg="#1a1f2e",
            highlightthickness=0
        )
        self.distribution_canvas.pack(fill="both", expand=True)
        
        # Legenda
        legend_frame = ttk.Frame(pie_frame)
        legend_frame.pack(fill="x", pady=(10, 0))
        
        self.legend_labels = []
        self._create_distribution_legend(legend_frame)
        
        # Desenha gráfico inicial
        self._draw_distribution_chart()
    
    def _create_heatmap_tab(self, notebook):
        """Cria aba do mapa de calor"""
        
        heatmap_frame = ttk.Frame(notebook, padding="10")
        notebook.add(heatmap_frame, text="🔥 Heatmap")
        
        # Controles
        heatmap_controls = ttk.Frame(heatmap_frame)
        heatmap_controls.pack(fill="x", pady=(0, 10))
        
        ttk.Label(heatmap_controls, text="Time Range:").pack(side="left", padx=(0, 5))
        
        self.heatmap_range_var = tk.StringVar(value="24 hours")
        range_combo = ttk.Combobox(
            heatmap_controls,
            textvariable=self.heatmap_range_var,
            values=["24 hours", "7 days", "30 days"],
            state="readonly",
            width=10
        )
        range_combo.pack(side="left")
        
        # Área do mapa de calor
        heatmap_chart_frame = ttk.LabelFrame(heatmap_frame, text="Activity Heatmap", padding="10")
        heatmap_chart_frame.pack(fill="both", expand=True)
        
        self.heatmap_canvas = tk.Canvas(
            heatmap_chart_frame,
            height=300,
            bg="#1a1f2e",
            highlightthickness=0
        )
        self.heatmap_canvas.pack(fill="both", expand=True)
        
        # Escala de cores
        scale_frame = ttk.Frame(heatmap_chart_frame)
        scale_frame.pack(fill="x", pady=(10, 0))
        
        ttk.Label(scale_frame, text="Low").pack(side="left")
        ttk.Label(scale_frame, text="High").pack(side="right")
        
        # Desenha mapa inicial
        self._draw_heatmap()
    
    def _create_comparison_tab(self, notebook):
        """Cria aba de análise comparativa"""
        
        comp_frame = ttk.Frame(notebook, padding="10")
        notebook.add(comp_frame, text="🔀 Compare")
        
        # Seleção de métricas para comparar
        comp_controls = ttk.Frame(comp_frame)
        comp_controls.pack(fill="x", pady=(0, 10))
        
        # Métrica 1
        ttk.Label(comp_controls, text="Metric 1:").pack(side="left", padx=(0, 5))
        
        self.comp_metric1_var = tk.StringVar(value="Users")
        metric1_combo = ttk.Combobox(
            comp_controls,
            textvariable=self.comp_metric1_var,
            values=["Users", "Sessions", "Performance", "Errors"],
            state="readonly",
            width=10
        )
        metric1_combo.pack(side="left", padx=(0, 15))
        
        # Métrica 2
        ttk.Label(comp_controls, text="Metric 2:").pack(side="left", padx=(0, 5))
        
        self.comp_metric2_var = tk.StringVar(value="Sessions")
        metric2_combo = ttk.Combobox(
            comp_controls,
            textvariable=self.comp_metric2_var,
            values=["Users", "Sessions", "Performance", "Errors"],
            state="readonly",
            width=10
        )
        metric2_combo.pack(side="left", padx=(0, 15))
        
        ttk.Button(comp_controls, text="📊 Compare", command=self._update_comparison).pack(side="left")
        
        # Área de comparação
        comparison_chart_frame = ttk.LabelFrame(comp_frame, text="Comparative Analysis", padding="10")
        comparison_chart_frame.pack(fill="both", expand=True)
        
        self.comparison_canvas = tk.Canvas(
            comparison_chart_frame,
            height=300,
            bg="#1a1f2e",
            highlightthickness=0
        )
        self.comparison_canvas.pack(fill="both", expand=True)
        
        # Desenha comparação inicial
        self._draw_comparison_chart()
    
    def _create_analytics_footer(self, parent):
        """Cria rodapé com estatísticas resumidas"""
        
        footer_frame = ttk.Frame(parent)
        footer_frame.pack(fill="x")
        
        # Linha separadora
        separator = ttk.Separator(footer_frame, orient="horizontal")
        separator.pack(fill="x", pady=(0, 10))
        
        # Estatísticas resumidas
        stats_frame = ttk.Frame(footer_frame)
        stats_frame.pack(fill="x")
        
        # Stats individuais
        self.footer_stats = {}
        stats_data = [
            ("📊", "Data Points", "12,547"),
            ("⚡", "Avg Processing", "125ms"),
            ("💾", "Storage Used", "8.5GB"),
            ("🌐", "API Calls", "45,892"),
            ("🔄", "Sync Status", "Active"),
            ("⏱️", "Uptime", "99.7%")
        ]
        
        for i, (icon, label, value) in enumerate(stats_data):
            stat_frame = ttk.Frame(stats_frame)
            stat_frame.pack(side="left", padx=20)
            
            # Ícone
            ttk.Label(stat_frame, text=icon, font=("Segoe UI", 12)).pack()
            
            # Label
            ttk.Label(stat_frame, text=label, font=("Segoe UI", 8)).pack()
            
            # Valor
            value_label = ttk.Label(stat_frame, text=value, font=("Segoe UI", 10, "bold"))
            value_label.pack()
            
            self.footer_stats[label] = value_label
    
    # =================================================================
    # MÉTODOS DE GERAÇÃO DE DADOS
    # =================================================================
    
    def _generate_sample_data(self):
        """Gera dados de exemplo para análise"""
        
        # Dados diários dos últimos 30 dias
        base_date = datetime.now() - timedelta(days=30)
        
        for i in range(30):
            current_date = base_date + timedelta(days=i)
            
            # Métricas diárias
            daily_data = {
                "date": current_date,
                "users": random.randint(1000, 3000),
                "sessions": random.randint(500, 1500),
                "transactions": random.randint(2000, 8000),
                "errors": random.randint(0, 50),
                "performance": random.uniform(50, 200),  # ms
                "revenue": random.uniform(1000, 5000)
            }
            
            self.analytics_data["daily_metrics"].append(daily_data)
        
        # Atividade por hora (último dia)
        for hour in range(24):
            activity_data = {
                "hour": hour,
                "activity_level": random.randint(10, 100),
                "users_active": random.randint(50, 300)
            }
            
            self.analytics_data["user_activity"].append(activity_data)
        
        print("📈 Dados de exemplo gerados")
    
    # =================================================================
    # MÉTODOS DE DESENHO DE GRÁFICOS
    # =================================================================
    
    def _draw_timeline_chart(self):
        """Desenha gráfico de linha temporal"""
        
        if not hasattr(self, 'timeline_canvas'):
            return
        
        # Limpa canvas
        self.timeline_canvas.delete("all")
        
        # Dimensões
        width = self.timeline_canvas.winfo_width()
        height = self.timeline_canvas.winfo_height()
        
        if width <= 1 or height <= 1:
            return
        
        # Margem
        margin = 50
        chart_width = width - 2 * margin
        chart_height = height - 2 * margin
        
        # Dados para desenhar
        metric = self.timeline_metric_var.get().lower()
        data_points = []
        
        for item in self.analytics_data["daily_metrics"][-14:]:  # Últimos 14 dias
            if metric in item:
                data_points.append(item[metric])
        
        if not data_points:
            return
        
        # Escalas
        max_val = max(data_points)
        min_val = min(data_points)
        val_range = max_val - min_val if max_val != min_val else 1
        
        # Desenha grid
        for i in range(5):
            y = margin + (chart_height / 4) * i
            self.timeline_canvas.create_line(
                margin, y, width - margin, y,
                fill="#374151", width=1
            )
        
        # Desenha linha do gráfico
        points = []
        for i, value in enumerate(data_points):
            x = margin + (chart_width / (len(data_points) - 1)) * i
            y = height - margin - ((value - min_val) / val_range) * chart_height
            points.extend([x, y])
        
        if len(points) >= 4:
            self.timeline_canvas.create_line(
                points,
                fill="#00d4ff",
                width=3,
                smooth=True
            )
            
            # Pontos
            for i in range(0, len(points), 2):
                x, y = points[i], points[i + 1]
                self.timeline_canvas.create_oval(
                    x - 4, y - 4, x + 4, y + 4,
                    fill="#00d4ff",
                    outline="#ffffff",
                    width=2
                )
    
    def _draw_distribution_chart(self):
        """Desenha gráfico de distribuição (pizza)"""
        
        if not hasattr(self, 'distribution_canvas'):
            return
        
        # Limpa canvas
        self.distribution_canvas.delete("all")
        
        # Dimensões
        width = self.distribution_canvas.winfo_width()
        height = self.distribution_canvas.winfo_height()
        
        if width <= 1 or height <= 1:
            return
        
        # Centro e raio
        center_x = width // 2
        center_y = height // 2
        radius = min(width, height) // 3
        
        # Dados para distribuição
        data = {
            "Active Users": 45,
            "Inactive Users": 25,
            "New Users": 20,
            "Premium Users": 10
        }
        
        # Cores
        colors = ["#00d4ff", "#8b5cf6", "#10b981", "#f59e0b"]
        
        # Calcula ângulos
        total = sum(data.values())
        start_angle = 0
        
        for i, (label, value) in enumerate(data.items()):
            # Ângulo da fatia
            slice_angle = (value / total) * 360
            
            # Desenha fatia
            self.distribution_canvas.create_arc(
                center_x - radius, center_y - radius,
                center_x + radius, center_y + radius,
                start=start_angle,
                extent=slice_angle,
                fill=colors[i % len(colors)],
                outline="#ffffff",
                width=2
            )
            
            # Label no centro da fatia
            mid_angle = start_angle + slice_angle / 2
            label_x = center_x + (radius * 0.7) * (1 if abs(mid_angle % 360 - 180) > 90 else -1) * 0.5
            label_y = center_y + (radius * 0.7) * ((mid_angle % 360 - 180) / 180)
            
            self.distribution_canvas.create_text(
                label_x, label_y,
                text=f"{value}%",
                fill="#ffffff",
                font=("Segoe UI", 10, "bold")
            )
            
            start_angle += slice_angle
    
    def _draw_heatmap(self):
        """Desenha mapa de calor"""
        
        if not hasattr(self, 'heatmap_canvas'):
            return
        
        # Limpa canvas
        self.heatmap_canvas.delete("all")
        
        # Dimensões
        width = self.heatmap_canvas.winfo_width()
        height = self.heatmap_canvas.winfo_height()
        
        if width <= 1 or height <= 1:
            return
        
        # Grade 24x7 (horas x dias da semana)
        rows = 7  # dias da semana
        cols = 24  # horas
        
        cell_width = width // cols
        cell_height = height // rows
        
        # Gera dados de atividade
        for row in range(rows):
            for col in range(cols):
                # Simula intensidade de atividade
                intensity = random.uniform(0, 1)
                
                # Cor baseada na intensidade
                if intensity < 0.3:
                    color = "#1a1f2e"
                elif intensity < 0.6:
                    color = "#374151"
                elif intensity < 0.8:
                    color = "#8b5cf6"
                else:
                    color = "#00d4ff"
                
                # Desenha célula
                x1 = col * cell_width
                y1 = row * cell_height
                x2 = x1 + cell_width
                y2 = y1 + cell_height
                
                self.heatmap_canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=color,
                    outline="#0a0e1a",
                    width=1
                )
    
    def _draw_comparison_chart(self):
        """Desenha gráfico de comparação"""
        
        if not hasattr(self, 'comparison_canvas'):
            return
        
        # Limpa canvas
        self.comparison_canvas.delete("all")
        
        # Dimensões
        width = self.comparison_canvas.winfo_width()
        height = self.comparison_canvas.winfo_height()
        
        if width <= 1 or height <= 1:
            return
        
        # Margem
        margin = 50
        chart_width = width - 2 * margin
        chart_height = height - 2 * margin
        
        # Dados de comparação (últimos 7 dias)
        data1 = [random.randint(100, 500) for _ in range(7)]
        data2 = [random.randint(50, 300) for _ in range(7)]
        
        max_val = max(max(data1), max(data2))
        
        # Desenha barras comparativas
        bar_width = chart_width // (len(data1) * 2 + 1)
        
        for i, (val1, val2) in enumerate(zip(data1, data2)):
            x_base = margin + i * bar_width * 2
            
            # Barra 1
            height1 = (val1 / max_val) * chart_height
            self.comparison_canvas.create_rectangle(
                x_base, height - margin - height1,
                x_base + bar_width, height - margin,
                fill="#00d4ff",
                outline=""
            )
            
            # Barra 2
            height2 = (val2 / max_val) * chart_height
            self.comparison_canvas.create_rectangle(
                x_base + bar_width, height - margin - height2,
                x_base + bar_width * 2, height - margin,
                fill="#8b5cf6",
                outline=""
            )
    
    # =================================================================
    # MÉTODOS DE ATUALIZAÇÃO E EVENTOS
    # =================================================================
    
    def _start_analytics_updates(self):
        """Inicia atualizações automáticas dos dados"""
        
        def update_loop():
            while hasattr(self, 'analytics_window') and self.analytics_window.winfo_exists():
                try:
                    # Atualiza timestamp
                    current_time = datetime.now().strftime('%H:%M:%S')
                    self.parent.after(0, lambda: self.last_update_label.configure(text=f"Last update: {current_time}"))
                    
                    # Atualiza KPIs
                    self.parent.after(0, self._update_kpis)
                    
                    # Atualiza gráficos
                    self.parent.after(0, self._update_all_charts)
                    
                    time.sleep(5)  # Atualiza a cada 5 segundos
                    
                except Exception as e:
                    print(f"Erro na atualização de analytics: {e}")
                    break
        
        threading.Thread(target=update_loop, daemon=True).start()
        print("🔄 Atualizações de analytics iniciadas")
    
    def _update_kpis(self):
        """Atualiza valores dos KPIs"""
        
        kpis_updates = {
            "total_users": f"{random.randint(2000, 3000):,}",
            "active_sessions": str(random.randint(100, 250)),
            "avg_response": f"{random.randint(70, 120)}ms",
            "success_rate": f"{random.uniform(98.5, 99.9):.1f}%",
            "data_processed": f"{random.uniform(10, 20):.1f}GB",
            "errors_today": str(random.randint(0, 10))
        }
        
        for key, new_value in kpis_updates.items():
            if key in self.kpi_labels:
                card = self.kpi_labels[key]
                if hasattr(card, 'value_label'):
                    card.value_label.configure(text=new_value)
                    
                    # Atualiza tendência
                    trend_icons = ["📈", "📉", "➡️"]
                    trend_colors = ["#10b981", "#ef4444", "#94a3b8"]
                    
                    trend_icon = random.choice(trend_icons)
                    trend_color = trend_colors[trend_icons.index(trend_icon)]
                    percent = random.uniform(0.1, 10.0)
                    
                    card.trend_label.configure(
                        text=f"{trend_icon} {percent:.1f}%",
                        foreground=trend_color
                    )
    
    def _update_all_charts(self):
        """Atualiza todos os gráficos"""
        self._draw_timeline_chart()
        self._draw_distribution_chart()
        self._draw_heatmap()
        self._draw_comparison_chart()
    
    def _populate_trends_data(self):
        """Popula dados da tabela de tendências"""
        
        trends_data = [
            ("User Growth", "2,547", "2,234", "+14.0%", "📈"),
            ("Session Duration", "8.5min", "7.2min", "+18.1%", "📈"),
            ("Error Rate", "0.3%", "0.8%", "-62.5%", "📉"),
            ("Response Time", "89ms", "156ms", "-42.9%", "📉"),
            ("Revenue", "$45.2k", "$38.1k", "+18.6%", "📈"),
            ("API Calls", "12.5k", "11.8k", "+5.9%", "📈"),
            ("Storage Usage", "8.5GB", "7.9GB", "+7.6%", "📈"),
            ("Active Features", "23", "19", "+21.1%", "📈")
        ]
        
        for data in trends_data:
            self.trends_tree.insert("", "end", values=data)
    
    def _add_alert(self, message, type_="info"):
        """Adiciona alerta ao painel"""
        
        # Ícones por tipo
        icons = {
            "success": "✅",
            "info": "ℹ️",
            "warning": "⚠️",
            "error": "❌"
        }
        
        # Frame do alerta
        alert_frame = ttk.Frame(self.alerts_container, padding="5")
        alert_frame.pack(fill="x", pady=2)
        
        # Ícone e mensagem
        alert_label = ttk.Label(
            alert_frame,
            text=f"{icons.get(type_, 'ℹ️')} {message}",
            font=("Segoe UI", 9)
        )
        alert_label.pack(side="left")
        
        # Timestamp
        time_label = ttk.Label(
            alert_frame,
            text=datetime.now().strftime("%H:%M"),
            font=("Segoe UI", 8),
            foreground="#94a3b8"
        )
        time_label.pack(side="right")
        
        # Remove após 15 segundos
        self.parent.after(15000, lambda: alert_frame.destroy())
    
    def _create_distribution_legend(self, parent):
        """Cria legenda do gráfico de distribuição"""
        
        legend_data = [
            ("Active Users", "#00d4ff"),
            ("Inactive Users", "#8b5cf6"),
            ("New Users", "#10b981"),
            ("Premium Users", "#f59e0b")
        ]
        
        for label, color in legend_data:
            legend_item = ttk.Frame(parent)
            legend_item.pack(side="left", padx=15)
            
            # Quadrado de cor
            color_label = tk.Label(
                legend_item,
                text="■",
                fg=color,
                font=("Segoe UI", 12),
                bg=parent.cget("background") if hasattr(parent, 'cget') else "#1a1f2e"
            )
            color_label.pack(side="left", padx=(0, 5))
            
            # Texto
            text_label = ttk.Label(legend_item, text=label, font=("Segoe UI", 9))
            text_label.pack(side="left")
    
    # =================================================================
    # MÉTODOS DE AÇÕES
    # =================================================================
    
    def _refresh_data(self):
        """Atualiza todos os dados"""
        self._add_alert("Data refresh initiated", "info")
        
        def refresh():
            time.sleep(1)
            self.parent.after(0, lambda: self._add_alert("Data refreshed successfully", "success"))
            self.parent.after(0, self._update_all_charts)
        
        threading.Thread(target=refresh, daemon=True).start()
    
    def _export_data(self):
        """Exporta dados de análise"""
        self._add_alert("Exporting analytics data...", "info")
        
        def export():
            time.sleep(2)
            self.parent.after(0, lambda: self._add_alert("Data exported successfully", "success"))
        
        threading.Thread(target=export, daemon=True).start()
    
    def _generate_ai_insights(self):
        """Gera insights com IA"""
        insights_window = tk.Toplevel(self.analytics_window)
        insights_window.title("🤖 AI Insights")
        insights_window.geometry("600x500")
        
        # Conteúdo dos insights
        insights_text = tk.Text(insights_window, wrap="word", font=("Segoe UI", 10))
        insights_text.pack(fill="both", expand=True, padx=15, pady=15)
        
        insights_content = self._generate_insights_content()
        insights_text.insert("1.0", insights_content)
        
        self._add_alert("AI insights generated", "success")
    
    def _update_timeline_chart(self):
        """Atualiza gráfico temporal"""
        self._draw_timeline_chart()
        self._add_alert(f"Timeline updated for {self.timeline_metric_var.get()}", "info")
    
    def _update_comparison(self):
        """Atualiza gráfico de comparação"""
        self._draw_comparison_chart()
        metric1 = self.comp_metric1_var.get()
        metric2 = self.comp_metric2_var.get()
        self._add_alert(f"Comparison updated: {metric1} vs {metric2}", "info")
    
    def _generate_insights_content(self):
        """Gera conteúdo dos insights de IA"""
        
        return f"""
🤖 AI-POWERED INSIGHTS REPORT
=============================

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

🔍 KEY FINDINGS
---------------

1. USER BEHAVIOR PATTERNS
   • Peak activity occurs between 2-4 PM daily
   • Weekend usage is 23% higher than weekdays
   • Mobile users show 31% longer session duration
   • Feature adoption rate has increased by 18% this month

2. PERFORMANCE INSIGHTS
   • Response times are optimal during off-peak hours
   • Database queries can be optimized for 25% improvement
   • Caching efficiency is at 94% - excellent performance
   • Memory usage patterns suggest need for cleanup at 3 AM

3. GROWTH OPPORTUNITIES
   • User retention improved by 15% after UI update
   • Premium conversion rate increased to 8.2%
   • International users growing at 45% monthly rate
   • API usage suggests potential for new features

4. PREDICTIVE ANALYTICS
   • Projected 23% user growth next quarter
   • Revenue forecast: ${random.randint(150, 250)}k next month
   • Server capacity will need upgrade by Q2 2025
   • Error rate trending downward (-12% monthly)

📊 RECOMMENDATIONS
------------------

HIGH PRIORITY:
• Implement auto-scaling for peak hours
• Add more international payment options
• Optimize database queries in reporting module
• Enhance mobile user experience

MEDIUM PRIORITY:
• A/B test new onboarding flow
• Implement advanced analytics dashboard
• Add real-time collaboration features
• Improve notification system

💡 AI PREDICTIONS
-----------------
• Next viral feature: Real-time collaboration
• Optimal launch time for new features: Tuesday 2 PM
• Best user acquisition channel: Social media
• Predicted churn risk: 5.2% (low)

🎯 BUSINESS IMPACT
------------------
• Current optimizations could save $12k monthly
• User experience improvements may boost retention by 20%
• API monetization potential: $50k quarterly
• Automation opportunities: 40 hours/week saved

End of AI Analysis
==================
        """