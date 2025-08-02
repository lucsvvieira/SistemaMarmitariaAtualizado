import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
import os

class SistemaMarmitaria:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Marmitaria - Controle de Estoque e Lucros")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f0f0f0')
        
        # Inicializar banco de dados
        self.inicializar_banco()
        
        # Criar interface
        self.criar_interface()
        
    def inicializar_banco(self):
        """Inicializa o banco de dados SQLite"""
        self.conn = sqlite3.connect('marmitaria.db')
        self.cursor = self.conn.cursor()
        
        # Criar tabelas se não existirem
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                preco_custo REAL NOT NULL,
                preco_venda REAL NOT NULL,
                quantidade_estoque INTEGER DEFAULT 0,
                unidade TEXT DEFAULT 'un'
            )
        ''')
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS vendas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto_id INTEGER,
                quantidade INTEGER,
                preco_unitario REAL,
                data_venda DATETIME,
                FOREIGN KEY (produto_id) REFERENCES produtos (id)
            )
        ''')
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS compras (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto_id INTEGER,
                quantidade INTEGER,
                preco_unitario REAL,
                data_compra DATETIME,
                FOREIGN KEY (produto_id) REFERENCES produtos (id)
            )
        ''')
        
        self.conn.commit()
        
    def criar_interface(self):
        """Cria a interface principal do sistema"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Título
        titulo = ttk.Label(main_frame, text="🍱 Sistema Marmitaria", 
                          font=('Arial', 16, 'bold'))
        titulo.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Notebook para abas
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Aba de Produtos
        self.criar_aba_produtos()
        
        # Aba de Vendas
        self.criar_aba_vendas()
        
        # Aba de Compras
        self.criar_aba_compras()
        
        # Aba de Relatórios
        self.criar_aba_relatorios()
        
        # Configurar expansão
        main_frame.rowconfigure(1, weight=1)
        
    def criar_aba_produtos(self):
        """Cria a aba de gerenciamento de produtos"""
        frame_produtos = ttk.Frame(self.notebook)
        self.notebook.add(frame_produtos, text="Produtos")
        
        # Frame esquerdo - Formulário
        frame_form = ttk.LabelFrame(frame_produtos, text="Adicionar/Editar Produto", padding="10")
        frame_form.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # Campos do formulário
        ttk.Label(frame_form, text="Nome:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.nome_produto = ttk.Entry(frame_form, width=30)
        self.nome_produto.grid(row=0, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(frame_form, text="Preço de Custo (R$):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.preco_custo = ttk.Entry(frame_form, width=30)
        self.preco_custo.grid(row=1, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(frame_form, text="Preço de Venda (R$):").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.preco_venda = ttk.Entry(frame_form, width=30)
        self.preco_venda.grid(row=2, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(frame_form, text="Quantidade:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.quantidade = ttk.Entry(frame_form, width=30)
        self.quantidade.grid(row=3, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(frame_form, text="Unidade:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.unidade = ttk.Combobox(frame_form, values=['un', 'kg', 'g', 'l', 'ml'], width=27)
        self.unidade.set('un')
        self.unidade.grid(row=4, column=1, pady=5, padx=(10, 0))
        
        # Botões
        frame_botoes = ttk.Frame(frame_form)
        frame_botoes.grid(row=5, column=0, columnspan=2, pady=20)
        
        ttk.Button(frame_botoes, text="Adicionar", command=self.adicionar_produto).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_botoes, text="Editar", command=self.editar_produto).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_botoes, text="Excluir", command=self.excluir_produto).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_botoes, text="Limpar", command=self.limpar_formulario).pack(side=tk.LEFT, padx=5)
        
        # Frame direito - Lista de produtos
        frame_lista = ttk.LabelFrame(frame_produtos, text="Produtos Cadastrados", padding="10")
        frame_lista.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Treeview para produtos
        colunas = ('ID', 'Nome', 'Custo', 'Venda', 'Estoque', 'Unidade', 'Lucro Unit.')
        self.tree_produtos = ttk.Treeview(frame_lista, columns=colunas, show='headings', height=15)
        
        for col in colunas:
            self.tree_produtos.heading(col, text=col)
            self.tree_produtos.column(col, width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_lista, orient=tk.VERTICAL, command=self.tree_produtos.yview)
        self.tree_produtos.configure(yscrollcommand=scrollbar.set)
        
        self.tree_produtos.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Configurar expansão
        frame_produtos.columnconfigure(1, weight=1)
        frame_produtos.rowconfigure(0, weight=1)
        frame_lista.columnconfigure(0, weight=1)
        frame_lista.rowconfigure(0, weight=1)
        
        # Binding para seleção
        self.tree_produtos.bind('<<TreeviewSelect>>', self.selecionar_produto)
        
        # Carregar produtos
        self.carregar_produtos()
        
    def criar_aba_vendas(self):
        """Cria a aba de vendas"""
        frame_vendas = ttk.Frame(self.notebook)
        self.notebook.add(frame_vendas, text="Vendas")
        
        # Frame esquerdo - Nova venda
        frame_nova_venda = ttk.LabelFrame(frame_vendas, text="Nova Venda", padding="10")
        frame_nova_venda.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        ttk.Label(frame_nova_venda, text="Produto:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.combo_produto_venda = ttk.Combobox(frame_nova_venda, width=30)
        self.combo_produto_venda.grid(row=0, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(frame_nova_venda, text="Quantidade:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.quantidade_venda = ttk.Entry(frame_nova_venda, width=30)
        self.quantidade_venda.grid(row=1, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(frame_nova_venda, text="Preço Unitário (R$):").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.preco_venda_unit = ttk.Entry(frame_nova_venda, width=30)
        self.preco_venda_unit.grid(row=2, column=1, pady=5, padx=(10, 0))
        
        ttk.Button(frame_nova_venda, text="Registrar Venda", 
                  command=self.registrar_venda).grid(row=3, column=0, columnspan=2, pady=20)
        
        # Frame direito - Histórico de vendas
        frame_historico = ttk.LabelFrame(frame_vendas, text="Histórico de Vendas", padding="10")
        frame_historico.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        colunas_vendas = ('ID', 'Produto', 'Qtd', 'Preço Unit.', 'Total', 'Data')
        self.tree_vendas = ttk.Treeview(frame_historico, columns=colunas_vendas, show='headings', height=15)
        
        for col in colunas_vendas:
            self.tree_vendas.heading(col, text=col)
            self.tree_vendas.column(col, width=100)
        
        scrollbar_vendas = ttk.Scrollbar(frame_historico, orient=tk.VERTICAL, command=self.tree_vendas.yview)
        self.tree_vendas.configure(yscrollcommand=scrollbar_vendas.set)
        
        self.tree_vendas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar_vendas.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Configurar expansão
        frame_vendas.columnconfigure(1, weight=1)
        frame_vendas.rowconfigure(0, weight=1)
        frame_historico.columnconfigure(0, weight=1)
        frame_historico.rowconfigure(0, weight=1)
        
        # Carregar dados
        self.carregar_produtos_combo()
        self.carregar_vendas()
        
    def criar_aba_compras(self):
        """Cria a aba de compras"""
        frame_compras = ttk.Frame(self.notebook)
        self.notebook.add(frame_compras, text="Compras")
        
        # Frame esquerdo - Nova compra
        frame_nova_compra = ttk.LabelFrame(frame_compras, text="Nova Compra", padding="10")
        frame_nova_compra.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        ttk.Label(frame_nova_compra, text="Produto:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.combo_produto_compra = ttk.Combobox(frame_nova_compra, width=30)
        self.combo_produto_compra.grid(row=0, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(frame_nova_compra, text="Quantidade:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.quantidade_compra = ttk.Entry(frame_nova_compra, width=30)
        self.quantidade_compra.grid(row=1, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(frame_nova_compra, text="Preço Unitário (R$):").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.preco_compra_unit = ttk.Entry(frame_nova_compra, width=30)
        self.preco_compra_unit.grid(row=2, column=1, pady=5, padx=(10, 0))
        
        ttk.Button(frame_nova_compra, text="Registrar Compra", 
                  command=self.registrar_compra).grid(row=3, column=0, columnspan=2, pady=20)
        
        # Frame direito - Histórico de compras
        frame_historico_compras = ttk.LabelFrame(frame_compras, text="Histórico de Compras", padding="10")
        frame_historico_compras.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        colunas_compras = ('ID', 'Produto', 'Qtd', 'Preço Unit.', 'Total', 'Data')
        self.tree_compras = ttk.Treeview(frame_historico_compras, columns=colunas_compras, show='headings', height=15)
        
        for col in colunas_compras:
            self.tree_compras.heading(col, text=col)
            self.tree_compras.column(col, width=100)
        
        scrollbar_compras = ttk.Scrollbar(frame_historico_compras, orient=tk.VERTICAL, command=self.tree_compras.yview)
        self.tree_compras.configure(yscrollcommand=scrollbar_compras.set)
        
        self.tree_compras.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar_compras.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Configurar expansão
        frame_compras.columnconfigure(1, weight=1)
        frame_compras.rowconfigure(0, weight=1)
        frame_historico_compras.columnconfigure(0, weight=1)
        frame_historico_compras.rowconfigure(0, weight=1)
        
        # Carregar dados
        self.carregar_produtos_combo_compra()
        self.carregar_compras()
        
    def criar_aba_relatorios(self):
        """Cria a aba de relatórios"""
        frame_relatorios = ttk.Frame(self.notebook)
        self.notebook.add(frame_relatorios, text="Relatórios")
        
        # Frame de estatísticas
        frame_stats = ttk.LabelFrame(frame_relatorios, text="Estatísticas Gerais", padding="10")
        frame_stats.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        self.lbl_total_produtos = ttk.Label(frame_stats, text="Total de Produtos: 0")
        self.lbl_total_produtos.grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.lbl_valor_estoque = ttk.Label(frame_stats, text="Valor Total em Estoque: R$ 0,00")
        self.lbl_valor_estoque.grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.lbl_vendas_hoje = ttk.Label(frame_stats, text="Vendas Hoje: R$ 0,00")
        self.lbl_vendas_hoje.grid(row=2, column=0, sticky=tk.W, pady=5)
        
        self.lbl_lucro_hoje = ttk.Label(frame_stats, text="Lucro Hoje: R$ 0,00")
        self.lbl_lucro_hoje.grid(row=3, column=0, sticky=tk.W, pady=5)
        
        self.lbl_vendas_mes = ttk.Label(frame_stats, text="Vendas do Mês: R$ 0,00")
        self.lbl_vendas_mes.grid(row=4, column=0, sticky=tk.W, pady=5)
        
        self.lbl_lucro_mes = ttk.Label(frame_stats, text="Lucro do Mês: R$ 0,00")
        self.lbl_lucro_mes.grid(row=5, column=0, sticky=tk.W, pady=5)
        
        ttk.Button(frame_stats, text="Atualizar Relatórios", 
                  command=self.atualizar_relatorios).grid(row=6, column=0, pady=20)
        
        # Frame de produtos com baixo estoque
        frame_baixo_estoque = ttk.LabelFrame(frame_relatorios, text="Produtos com Baixo Estoque", padding="10")
        frame_baixo_estoque.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        colunas_baixo_estoque = ('Produto', 'Estoque Atual', 'Unidade')
        self.tree_baixo_estoque = ttk.Treeview(frame_baixo_estoque, columns=colunas_baixo_estoque, show='headings', height=10)
        
        for col in colunas_baixo_estoque:
            self.tree_baixo_estoque.heading(col, text=col)
            self.tree_baixo_estoque.column(col, width=150)
        
        scrollbar_baixo_estoque = ttk.Scrollbar(frame_baixo_estoque, orient=tk.VERTICAL, command=self.tree_baixo_estoque.yview)
        self.tree_baixo_estoque.configure(yscrollcommand=scrollbar_baixo_estoque.set)
        
        self.tree_baixo_estoque.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar_baixo_estoque.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Configurar expansão
        frame_relatorios.columnconfigure(1, weight=1)
        frame_relatorios.rowconfigure(0, weight=1)
        frame_baixo_estoque.columnconfigure(0, weight=1)
        frame_baixo_estoque.rowconfigure(0, weight=1)
        
        # Carregar relatórios
        self.atualizar_relatorios()
        
    # Métodos para produtos
    def adicionar_produto(self):
        """Adiciona um novo produto"""
        try:
            nome = self.nome_produto.get().strip()
            preco_custo = float(self.preco_custo.get().replace(',', '.'))
            preco_venda = float(self.preco_venda.get().replace(',', '.'))
            quantidade = int(self.quantidade.get())
            unidade = self.unidade.get()
            
            if not nome:
                messagebox.showerror("Erro", "Nome do produto é obrigatório!")
                return
                
            self.cursor.execute('''
                INSERT INTO produtos (nome, preco_custo, preco_venda, quantidade_estoque, unidade)
                VALUES (?, ?, ?, ?, ?)
            ''', (nome, preco_custo, preco_venda, quantidade, unidade))
            
            self.conn.commit()
            self.carregar_produtos()
            self.limpar_formulario()
            messagebox.showinfo("Sucesso", "Produto adicionado com sucesso!")
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira valores numéricos válidos!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao adicionar produto: {str(e)}")
            
    def editar_produto(self):
        """Edita um produto selecionado"""
        selecao = self.tree_produtos.selection()
        if not selecao:
            messagebox.showwarning("Aviso", "Selecione um produto para editar!")
            return
            
        try:
            produto_id = self.tree_produtos.item(selecao[0])['values'][0]
            nome = self.nome_produto.get().strip()
            preco_custo = float(self.preco_custo.get().replace(',', '.'))
            preco_venda = float(self.preco_venda.get().replace(',', '.'))
            quantidade = int(self.quantidade.get())
            unidade = self.unidade.get()
            
            if not nome:
                messagebox.showerror("Erro", "Nome do produto é obrigatório!")
                return
                
            self.cursor.execute('''
                UPDATE produtos 
                SET nome=?, preco_custo=?, preco_venda=?, quantidade_estoque=?, unidade=?
                WHERE id=?
            ''', (nome, preco_custo, preco_venda, quantidade, unidade, produto_id))
            
            self.conn.commit()
            self.carregar_produtos()
            self.limpar_formulario()
            messagebox.showinfo("Sucesso", "Produto atualizado com sucesso!")
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira valores numéricos válidos!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao editar produto: {str(e)}")
            
    def excluir_produto(self):
        """Exclui um produto selecionado"""
        selecao = self.tree_produtos.selection()
        if not selecao:
            messagebox.showwarning("Aviso", "Selecione um produto para excluir!")
            return
            
        if messagebox.askyesno("Confirmar", "Tem certeza que deseja excluir este produto?"):
            produto_id = self.tree_produtos.item(selecao[0])['values'][0]
            
            try:
                self.cursor.execute('DELETE FROM produtos WHERE id=?', (produto_id,))
                self.conn.commit()
                self.carregar_produtos()
                self.limpar_formulario()
                messagebox.showinfo("Sucesso", "Produto excluído com sucesso!")
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao excluir produto: {str(e)}")
                
    def selecionar_produto(self, event):
        """Preenche o formulário com dados do produto selecionado"""
        selecao = self.tree_produtos.selection()
        if selecao:
            valores = self.tree_produtos.item(selecao[0])['values']
            self.nome_produto.delete(0, tk.END)
            self.nome_produto.insert(0, valores[1])
            self.preco_custo.delete(0, tk.END)
            self.preco_custo.insert(0, str(valores[2]))
            self.preco_venda.delete(0, tk.END)
            self.preco_venda.insert(0, str(valores[3]))
            self.quantidade.delete(0, tk.END)
            self.quantidade.insert(0, str(valores[4]))
            self.unidade.set(valores[5])
            
    def limpar_formulario(self):
        """Limpa todos os campos do formulário"""
        self.nome_produto.delete(0, tk.END)
        self.preco_custo.delete(0, tk.END)
        self.preco_venda.delete(0, tk.END)
        self.quantidade.delete(0, tk.END)
        self.unidade.set('un')
        
    def carregar_produtos(self):
        """Carrega a lista de produtos na treeview"""
        # Limpar treeview
        for item in self.tree_produtos.get_children():
            self.tree_produtos.delete(item)
            
        # Carregar produtos
        self.cursor.execute('''
            SELECT id, nome, preco_custo, preco_venda, quantidade_estoque, unidade,
                   (preco_venda - preco_custo) as lucro_unitario
            FROM produtos
            ORDER BY nome
        ''')
        
        for row in self.cursor.fetchall():
            self.tree_produtos.insert('', 'end', values=(
                row[0], row[1], f"R$ {row[2]:.2f}", f"R$ {row[3]:.2f}", 
                row[4], row[5], f"R$ {row[6]:.2f}"
            ))
            
    def carregar_produtos_combo(self):
        """Carrega produtos no combobox de vendas"""
        self.cursor.execute('SELECT id, nome FROM produtos ORDER BY nome')
        produtos = self.cursor.fetchall()
        self.combo_produto_venda['values'] = [f"{p[0]} - {p[1]}" for p in produtos]
        
    def carregar_produtos_combo_compra(self):
        """Carrega produtos no combobox de compras"""
        self.cursor.execute('SELECT id, nome FROM produtos ORDER BY nome')
        produtos = self.cursor.fetchall()
        self.combo_produto_compra['values'] = [f"{p[0]} - {p[1]}" for p in produtos]
        
    # Métodos para vendas
    def registrar_venda(self):
        """Registra uma nova venda"""
        try:
            if not self.combo_produto_venda.get():
                messagebox.showerror("Erro", "Selecione um produto!")
                return
                
            produto_id = int(self.combo_produto_venda.get().split(' - ')[0])
            quantidade = int(self.quantidade_venda.get())
            preco_unitario = float(self.preco_venda_unit.get().replace(',', '.'))
            
            if quantidade <= 0:
                messagebox.showerror("Erro", "Quantidade deve ser maior que zero!")
                return
                
            # Verificar estoque
            self.cursor.execute('SELECT quantidade_estoque FROM produtos WHERE id=?', (produto_id,))
            estoque_atual = self.cursor.fetchone()[0]
            
            if quantidade > estoque_atual:
                messagebox.showerror("Erro", "Quantidade insuficiente em estoque!")
                return
                
            # Registrar venda
            data_venda = datetime.now()
            self.cursor.execute('''
                INSERT INTO vendas (produto_id, quantidade, preco_unitario, data_venda)
                VALUES (?, ?, ?, ?)
            ''', (produto_id, quantidade, preco_unitario, data_venda))
            
            # Atualizar estoque
            self.cursor.execute('''
                UPDATE produtos 
                SET quantidade_estoque = quantidade_estoque - ?
                WHERE id = ?
            ''', (quantidade, produto_id))
            
            self.conn.commit()
            self.carregar_vendas()
            self.carregar_produtos()
            self.limpar_campos_venda()
            messagebox.showinfo("Sucesso", "Venda registrada com sucesso!")
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira valores numéricos válidos!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao registrar venda: {str(e)}")
            
    def carregar_vendas(self):
        """Carrega o histórico de vendas"""
        for item in self.tree_vendas.get_children():
            self.tree_vendas.delete(item)
            
        self.cursor.execute('''
            SELECT v.id, p.nome, v.quantidade, v.preco_unitario, 
                   (v.quantidade * v.preco_unitario) as total, v.data_venda
            FROM vendas v
            JOIN produtos p ON v.produto_id = p.id
            ORDER BY v.data_venda DESC
        ''')
        
        for row in self.cursor.fetchall():
            data = datetime.fromisoformat(row[5]).strftime('%d/%m/%Y %H:%M')
            self.tree_vendas.insert('', 'end', values=(
                row[0], row[1], row[2], f"R$ {row[3]:.2f}", 
                f"R$ {row[4]:.2f}", data
            ))
            
    def limpar_campos_venda(self):
        """Limpa os campos da aba de vendas"""
        self.combo_produto_venda.set('')
        self.quantidade_venda.delete(0, tk.END)
        self.preco_venda_unit.delete(0, tk.END)
        
    # Métodos para compras
    def registrar_compra(self):
        """Registra uma nova compra"""
        try:
            if not self.combo_produto_compra.get():
                messagebox.showerror("Erro", "Selecione um produto!")
                return
                
            produto_id = int(self.combo_produto_compra.get().split(' - ')[0])
            quantidade = int(self.quantidade_compra.get())
            preco_unitario = float(self.preco_compra_unit.get().replace(',', '.'))
            
            if quantidade <= 0:
                messagebox.showerror("Erro", "Quantidade deve ser maior que zero!")
                return
                
            # Registrar compra
            data_compra = datetime.now()
            self.cursor.execute('''
                INSERT INTO compras (produto_id, quantidade, preco_unitario, data_compra)
                VALUES (?, ?, ?, ?)
            ''', (produto_id, quantidade, preco_unitario, data_compra))
            
            # Atualizar estoque
            self.cursor.execute('''
                UPDATE produtos 
                SET quantidade_estoque = quantidade_estoque + ?
                WHERE id = ?
            ''', (quantidade, produto_id))
            
            self.conn.commit()
            self.carregar_compras()
            self.carregar_produtos()
            self.limpar_campos_compra()
            messagebox.showinfo("Sucesso", "Compra registrada com sucesso!")
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira valores numéricos válidos!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao registrar compra: {str(e)}")
            
    def carregar_compras(self):
        """Carrega o histórico de compras"""
        for item in self.tree_compras.get_children():
            self.tree_compras.delete(item)
            
        self.cursor.execute('''
            SELECT c.id, p.nome, c.quantidade, c.preco_unitario, 
                   (c.quantidade * c.preco_unitario) as total, c.data_compra
            FROM compras c
            JOIN produtos p ON c.produto_id = p.id
            ORDER BY c.data_compra DESC
        ''')
        
        for row in self.cursor.fetchall():
            data = datetime.fromisoformat(row[5]).strftime('%d/%m/%Y %H:%M')
            self.tree_compras.insert('', 'end', values=(
                row[0], row[1], row[2], f"R$ {row[3]:.2f}", 
                f"R$ {row[4]:.2f}", data
            ))
            
    def limpar_campos_compra(self):
        """Limpa os campos da aba de compras"""
        self.combo_produto_compra.set('')
        self.quantidade_compra.delete(0, tk.END)
        self.preco_compra_unit.delete(0, tk.END)
        
    # Métodos para relatórios
    def atualizar_relatorios(self):
        """Atualiza todos os relatórios"""
        # Total de produtos
        self.cursor.execute('SELECT COUNT(*) FROM produtos')
        total_produtos = self.cursor.fetchone()[0]
        self.lbl_total_produtos.config(text=f"Total de Produtos: {total_produtos}")
        
        # Valor total em estoque
        self.cursor.execute('''
            SELECT SUM(quantidade_estoque * preco_custo) 
            FROM produtos 
            WHERE quantidade_estoque > 0
        ''')
        valor_estoque = self.cursor.fetchone()[0] or 0
        self.lbl_valor_estoque.config(text=f"Valor Total em Estoque: R$ {valor_estoque:.2f}")
        
        # Vendas e lucro de hoje
        hoje = datetime.now().strftime('%Y-%m-%d')
        self.cursor.execute('''
            SELECT SUM(v.quantidade * v.preco_unitario) as total_vendas,
                   SUM(v.quantidade * (v.preco_unitario - p.preco_custo)) as lucro
            FROM vendas v
            JOIN produtos p ON v.produto_id = p.id
            WHERE DATE(v.data_venda) = ?
        ''', (hoje,))
        
        resultado = self.cursor.fetchone()
        vendas_hoje = resultado[0] or 0
        lucro_hoje = resultado[1] or 0
        
        self.lbl_vendas_hoje.config(text=f"Vendas Hoje: R$ {vendas_hoje:.2f}")
        self.lbl_lucro_hoje.config(text=f"Lucro Hoje: R$ {lucro_hoje:.2f}")
        
        # Vendas e lucro do mês
        mes_atual = datetime.now().strftime('%Y-%m')
        self.cursor.execute('''
            SELECT SUM(v.quantidade * v.preco_unitario) as total_vendas,
                   SUM(v.quantidade * (v.preco_unitario - p.preco_custo)) as lucro
            FROM vendas v
            JOIN produtos p ON v.produto_id = p.id
            WHERE strftime('%Y-%m', v.data_venda) = ?
        ''', (mes_atual,))
        
        resultado = self.cursor.fetchone()
        vendas_mes = resultado[0] or 0
        lucro_mes = resultado[1] or 0
        
        self.lbl_vendas_mes.config(text=f"Vendas do Mês: R$ {vendas_mes:.2f}")
        self.lbl_lucro_mes.config(text=f"Lucro do Mês: R$ {lucro_mes:.2f}")
        
        # Produtos com baixo estoque (menos de 10 unidades)
        for item in self.tree_baixo_estoque.get_children():
            self.tree_baixo_estoque.delete(item)
            
        self.cursor.execute('''
            SELECT nome, quantidade_estoque, unidade
            FROM produtos
            WHERE quantidade_estoque < 10
            ORDER BY quantidade_estoque ASC
        ''')
        
        for row in self.cursor.fetchall():
            self.tree_baixo_estoque.insert('', 'end', values=(
                row[0], row[1], row[2]
            ))

def main():
    root = tk.Tk()
    app = SistemaMarmitaria(root)
    root.mainloop()

if __name__ == "__main__":
    main() 