# main.py
import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from datetime import datetime

class LojaGames:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🎮 Loja de Games - Sistema Completo")
        self.root.geometry("500x600")
        self.root.configure(bg='#1a1a2e')
        self.root.resizable(True, True)
        
        # Configurar estilo
        self.setup_styles()
        
        self.conectar_banco()
        self.criar_menu_principal()
    
    def setup_styles(self):
        """Configura estilos personalizados"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar cores
        style.configure('TFrame', background='#1a1a2e')
        style.configure('TLabel', background='#1a1a2e', foreground='white', font=('Arial', 10))
        style.configure('TButton', font=('Arial', 10, 'bold'), padding=10)
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'), foreground='#6a11cb')
        
        # Configurar Treeview
        style.configure('Treeview', 
                       background='#1a1a2e',
                       foreground='white',
                       fieldbackground='#1a1a2e',
                       font=('Arial', 9))
        style.configure('Treeview.Heading', 
                       background='#6a11cb',
                       foreground='white',
                       font=('Arial', 10, 'bold'))
    
    def conectar_banco(self):
        try:
            self.conn = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='loja_games'
            )
        except:
            messagebox.showerror("Erro", "Verifique o XAMPP MySQL!")
    
    def criar_menu_principal(self):
        # Header
        header_frame = tk.Frame(self.root, bg='#16213e', height=100)
        header_frame.pack(fill='x', padx=10, pady=10)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, 
                              text="🎮 LOJA DE GAMES", 
                              font=('Arial', 24, 'bold'),
                              bg='#16213e',
                              fg='#6a11cb')
        title_label.pack(pady=20)
        
        subtitle_label = tk.Label(header_frame,
                                 text="Sistema de Gerenciamento Completo",
                                 font=('Arial', 12),
                                 bg='#16213e',
                                 fg='#8a2be2')
        subtitle_label.pack()
        
        # Container principal
        main_frame = tk.Frame(self.root, bg='#1a1a2e')
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        botoes = [
            ("🎮 Gerenciar Jogos", "#6a11cb", self.janela_jogos),
            ("👥 Gerenciar Clientes", "#8a2be2", self.janela_clientes),
            ("💰 Realizar Venda", "#9370db", self.janela_vendas),
            ("📊 Estoque", "#4b0082", self.janela_estoque),
            ("💳 Vendas Realizadas", "#483d8b", self.janela_relatorio_vendas),
            ("👤 Clientes Cadastrados", "#6a5acd", self.janela_relatorio_clientes),
            ("🎯 Jogos por Categoria", "#7b68ee", self.janela_categorias),
            ("📈 Estatísticas", "#836fff", self.janela_estatisticas),
            ("🔍 Buscar Jogo", "#9370db", self.janela_busca),
            ("🔄 Atualizar Preços", "#8a2be2", self.janela_atualizar_precos),
            ("📋 Relatório Financeiro", "#6a11cb", self.janela_financeiro),
            ("⚙️ Configurações", "#4b0082", self.janela_configuracoes)
        ]
        
        # Criar botões em grid 4x3
        for i, (texto, cor, comando) in enumerate(botoes):
            row = i // 3
            col = i % 3
            
            btn = tk.Button(main_frame,
                          text=texto,
                          command=comando,
                          font=('Arial', 10, 'bold'),
                          bg=cor,
                          fg='white',
                          width=15,
                          height=3,
                          relief='raised',
                          bd=3)
            btn.grid(row=row, column=col, padx=8, pady=8, sticky='nsew')
            
            # Configurar grid para expandir
            main_frame.grid_rowconfigure(row, weight=1)
            main_frame.grid_columnconfigure(col, weight=1)
        
        # Status bar
        status_frame = tk.Frame(self.root, bg='#16213e', height=30)
        status_frame.pack(fill='x', side='bottom')
        status_frame.pack_propagate(False)
        
        status_label = tk.Label(status_frame,
                               text="✅ Conectado ao Banco de Dados | 🎮 Loja de Games - Sistema Ativo",
                               font=('Arial', 8),
                               bg='#16213e',
                               fg='#00ff00')
        status_label.pack(pady=5)
    
    def criar_frame_padrao(self, titulo, largura=700, altura=500):
        """Criar janela padrão com estilo consistente"""
        janela = tk.Toplevel(self.root)
        janela.title(titulo)
        janela.geometry(f"{largura}x{altura}")
        janela.configure(bg='#1a1a2e')
        janela.transient(self.root)
        janela.grab_set()
        
        # Header da janela
        header = tk.Frame(janela, bg='#16213e', height=60)
        header.pack(fill='x', padx=10, pady=10)
        header.pack_propagate(False)
        
        tk.Label(header, 
                text=titulo, 
                font=('Arial', 16, 'bold'),
                bg='#16213e',
                fg='#6a11cb').pack(pady=15)
        
        return janela

    # JANELA 1: Gerenciar Jogos
    def janela_jogos(self):
        janela = self.criar_frame_padrao("🎮 Gerenciar Jogos", 700, 500)
        
        # Formulário
        form_frame = tk.LabelFrame(janela, text="Cadastrar Novo Jogo", 
                                 font=('Arial', 12, 'bold'),
                                 bg='#1a1a2e', fg='white',
                                 relief='ridge', bd=2)
        form_frame.pack(fill='x', padx=15, pady=10)
        
        campos = [
            ("Nome:", tk.Entry(form_frame, width=30, font=('Arial', 10))),
            ("Preço:", tk.Entry(form_frame, width=15, font=('Arial', 10))),
            ("Categoria:", tk.Entry(form_frame, width=20, font=('Arial', 10))),
            ("Estoque:", tk.Entry(form_frame, width=10, font=('Arial', 10)))
        ]
        
        entries = {}
        for i, (label, entry) in enumerate(campos):
            tk.Label(form_frame, text=label, bg='#1a1a2e', fg='white', 
                    font=('Arial', 9)).grid(row=i, column=0, padx=10, pady=8, sticky='w')
            entry.grid(row=i, column=1, padx=10, pady=8)
            entries[label] = entry
        
        def adicionar():
            try:
                cursor = self.conn.cursor()
                cursor.execute("INSERT INTO jogos (nome, preco, categoria, estoque) VALUES (%s, %s, %s, %s)",
                             (entries["Nome:"].get(), float(entries["Preço:"].get()), 
                              entries["Categoria:"].get(), int(entries["Estoque:"].get())))
                self.conn.commit()
                messagebox.showinfo("Sucesso", "🎮 Jogo adicionado com sucesso!")
                atualizar_lista()
                # Limpar campos
                for entry in entries.values():
                    entry.delete(0, tk.END)
            except Exception as e:
                messagebox.showerror("Erro", f"❌ Erro ao adicionar jogo:\n{str(e)}")
        
        tk.Button(form_frame, text="➕ Adicionar Jogo", command=adicionar,
                 bg='#6a11cb', fg='white', font=('Arial', 10, 'bold')).grid(row=4, column=0, columnspan=2, pady=15)
        
        # Lista
        list_frame = tk.LabelFrame(janela, text="📋 Jogos Cadastrados", 
                                 font=('Arial', 12, 'bold'),
                                 bg='#1a1a2e', fg='white',
                                 relief='ridge', bd=2)
        list_frame.pack(fill='both', expand=True, padx=15, pady=10)
        
        tree = ttk.Treeview(list_frame, columns=('ID', 'Nome', 'Preço', 'Categoria', 'Estoque'), show='headings', height=10)
        tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        for col in tree['columns']:
            tree.heading(col, text=col)
            tree.column(col, width=100)
        
        tree.column('Nome', width=200)
        
        def atualizar_lista():
            for item in tree.get_children():
                tree.delete(item)
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM jogos")
            for jogo in cursor.fetchall():
                tree.insert('', 'end', values=jogo)
        
        atualizar_lista()
    
    # JANELA 2: Gerenciar Clientes
    def janela_clientes(self):
        janela = self.criar_frame_padrao("👥 Gerenciar Clientes", 600, 450)
        
        # Formulário
        form_frame = tk.LabelFrame(janela, text="Cadastrar Novo Cliente",
                                 font=('Arial', 12, 'bold'),
                                 bg='#1a1a2e', fg='white',
                                 relief='ridge', bd=2)
        form_frame.pack(fill='x', padx=15, pady=10)
        
        tk.Label(form_frame, text="Nome:", bg='#1a1a2e', fg='white', 
                font=('Arial', 10)).grid(row=0, column=0, padx=10, pady=10, sticky='w')
        nome = tk.Entry(form_frame, width=30, font=('Arial', 10))
        nome.grid(row=0, column=1, pady=10)
        
        tk.Label(form_frame, text="Email:", bg='#1a1a2e', fg='white',
                font=('Arial', 10)).grid(row=1, column=0, padx=10, pady=10, sticky='w')
        email = tk.Entry(form_frame, width=30, font=('Arial', 10))
        email.grid(row=1, column=1, pady=10)
        
        def adicionar_cliente():
            try:
                cursor = self.conn.cursor()
                cursor.execute("INSERT INTO clientes (nome, email) VALUES (%s, %s)", (nome.get(), email.get()))
                self.conn.commit()
                messagebox.showinfo("Sucesso", "👤 Cliente adicionado com sucesso!")
                atualizar_lista()
                nome.delete(0, tk.END)
                email.delete(0, tk.END)
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao adicionar cliente: {e}")
        
        tk.Button(form_frame, text="➕ Adicionar Cliente", command=adicionar_cliente,
                 bg='#8a2be2', fg='white', font=('Arial', 10, 'bold')).grid(row=2, column=0, columnspan=2, pady=15)
        
        # Lista de clientes
        list_frame = tk.LabelFrame(janela, text="📋 Clientes Cadastrados",
                                 font=('Arial', 12, 'bold'),
                                 bg='#1a1a2e', fg='white',
                                 relief='ridge', bd=2)
        list_frame.pack(fill='both', expand=True, padx=15, pady=10)
        
        tree = ttk.Treeview(list_frame, columns=('ID', 'Nome', 'Email'), show='headings', height=10)
        tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        for col in tree['columns']:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        tree.column('Nome', width=200)
        tree.column('Email', width=150)
        
        def atualizar_lista():
            for item in tree.get_children():
                tree.delete(item)
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM clientes")
            for cliente in cursor.fetchall():
                tree.insert('', 'end', values=cliente)
        
        atualizar_lista()
    
    # JANELA 3: Realizar Venda
    def janela_vendas(self):
        janela = self.criar_frame_padrao("💰 Realizar Venda", 500, 400)
        
        # Container principal
        main_frame = tk.Frame(janela, bg='#1a1a2e')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Cliente
        tk.Label(main_frame, text="👤 Selecione o Cliente:", 
                bg='#1a1a2e', fg='white', font=('Arial', 11, 'bold')).pack(pady=5)
        
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, nome FROM clientes")
        clientes = cursor.fetchall()
        cliente_var = tk.StringVar()
        cliente_combo = ttk.Combobox(main_frame, textvariable=cliente_var, width=30, font=('Arial', 10))
        cliente_combo['values'] = [f"{c[0]} - {c[1]}" for c in clientes]
        cliente_combo.pack(pady=10)
        
        # Jogo
        tk.Label(main_frame, text="🎮 Selecione o Jogo:", 
                bg='#1a1a2e', fg='white', font=('Arial', 11, 'bold')).pack(pady=5)
        
        cursor.execute("SELECT id, nome, preco FROM jogos WHERE estoque > 0")
        jogos = cursor.fetchall()
        jogo_var = tk.StringVar()
        jogo_combo = ttk.Combobox(main_frame, textvariable=jogo_var, width=30, font=('Arial', 10))
        jogo_combo['values'] = [f"{j[0]} - {j[1]} - R$ {j[2]}" for j in jogos]
        jogo_combo.pack(pady=10)
        
        tk.Label(main_frame, text="🔢 Quantidade:", 
                bg='#1a1a2e', fg='white', font=('Arial', 11, 'bold')).pack(pady=5)
        
        quantidade = tk.Entry(main_frame, width=10, font=('Arial', 12), justify='center')
        quantidade.insert(0, "1")
        quantidade.pack(pady=10)
        
        def finalizar_venda():
            if not cliente_var.get() or not jogo_var.get():
                messagebox.showwarning("Aviso", "⚠️ Selecione cliente e jogo!")
                return
            
            try:
                cliente_id = cliente_var.get().split(' - ')[0]
                jogo_id = jogo_var.get().split(' - ')[0]
                qtd = int(quantidade.get())
                
                # Buscar preço do jogo
                cursor.execute("SELECT preco FROM jogos WHERE id = %s", (jogo_id,))
                preco = cursor.fetchone()[0]
                total = preco * qtd
                
                # Registrar venda
                cursor.execute("INSERT INTO vendas (cliente_id, total) VALUES (%s, %s)", (cliente_id, total))
                venda_id = cursor.lastrowid
                
                # Atualizar estoque
                cursor.execute("UPDATE jogos SET estoque = estoque - %s WHERE id = %s", (qtd, jogo_id))
                self.conn.commit()
                
                messagebox.showinfo("Sucesso", f"✅ Venda realizada!\nTotal: R$ {total:.2f}")
                janela.destroy()
                
            except Exception as e:
                messagebox.showerror("Erro", f"❌ Erro ao realizar venda:\n{str(e)}")
        
        tk.Button(main_frame, text="💰 FINALIZAR VENDA", command=finalizar_venda,
                 bg='#00ff00', fg='black', font=('Arial', 14, 'bold'),
                 width=20, height=2).pack(pady=20)
    
    # JANELA 4: Estoque
    def janela_estoque(self):
        janela = self.criar_frame_padrao("📊 Controle de Estoque", 550, 400)
        
        tree = ttk.Treeview(janela, columns=('ID', 'Jogo', 'Estoque', 'Status'), show='headings', height=12)
        tree.pack(fill='both', expand=True, padx=15, pady=15)
        
        for col in tree['columns']:
            tree.heading(col, text=col)
            tree.column(col, width=100)
        
        tree.column('Jogo', width=250)
        
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, nome, estoque FROM jogos ORDER BY estoque")
        for jogo in cursor.fetchall():
            status = "✅ Bom" if jogo[2] > 10 else "⚠️ Baixo" if jogo[2] > 0 else "❌ Esgotado"
            tree.insert('', 'end', values=(jogo[0], jogo[1], jogo[2], status))
    
    # JANELA 5: Vendas Realizadas
    def janela_relatorio_vendas(self):
        janela = self.criar_frame_padrao("💳 Vendas Realizadas", 700, 500)
        
        tree = ttk.Treeview(janela, columns=('ID', 'Cliente', 'Data', 'Total'), show='headings', height=15)
        tree.pack(fill='both', expand=True, padx=15, pady=15)
        
        for col in tree['columns']:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        tree.column('Cliente', width=200)
        
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT v.id, c.nome, v.data_venda, v.total 
            FROM vendas v 
            JOIN clientes c ON v.cliente_id = c.id 
            ORDER BY v.data_venda DESC
        """)
        
        total_geral = 0
        for venda in cursor.fetchall():
            tree.insert('', 'end', values=venda)
            total_geral += venda[3]
        
        # Total
        total_frame = tk.Frame(janela, bg='#16213e')
        total_frame.pack(fill='x', padx=15, pady=10)
        
        tk.Label(total_frame, text=f"💰 Total Geral: R$ {total_geral:.2f}", 
                font=('Arial', 14, 'bold'), bg='#16213e', fg='#00ff00').pack()
    
    # JANELA 6: Clientes Cadastrados
    def janela_relatorio_clientes(self):
        janela = self.criar_frame_padrao("👤 Clientes Cadastrados", 500, 400)
        
        tree = ttk.Treeview(janela, columns=('ID', 'Nome', 'Email'), show='headings', height=12)
        tree.pack(fill='both', expand=True, padx=15, pady=15)
        
        for col in tree['columns']:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        tree.column('Nome', width=200)
        tree.column('Email', width=160)
        
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM clientes ORDER BY nome")
        for cliente in cursor.fetchall():
            tree.insert('', 'end', values=cliente)
    
    # JANELA 7: Jogos por Categoria
    def janela_categorias(self):
        janela = self.criar_frame_padrao("🎯 Jogos por Categoria", 450, 400)
        
        tree = ttk.Treeview(janela, columns=('Categoria', 'Qtd Jogos', 'Estoque Total'), show='headings', height=12)
        tree.pack(fill='both', expand=True, padx=15, pady=15)
        
        for col in tree['columns']:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT categoria, COUNT(*), SUM(estoque) 
            FROM jogos 
            GROUP BY categoria 
            ORDER BY COUNT(*) DESC
        """)
        
        for cat in cursor.fetchall():
            tree.insert('', 'end', values=cat)
    
    # JANELA 8: Estatísticas
    def janela_estatisticas(self):
        janela = self.criar_frame_padrao("📈 Estatísticas da Loja", 450, 350)
        
        cursor = self.conn.cursor()
        
        # Total de jogos
        cursor.execute("SELECT COUNT(*) FROM jogos")
        total_jogos = cursor.fetchone()[0]
        
        # Total de clientes
        cursor.execute("SELECT COUNT(*) FROM clientes")
        total_clientes = cursor.fetchone()[0]
        
        # Total de vendas
        cursor.execute("SELECT COUNT(*), SUM(total) FROM vendas")
        vendas = cursor.fetchone()
        total_vendas = vendas[0]
        faturamento = vendas[1] or 0
        
        # Jogo mais caro
        cursor.execute("SELECT nome, preco FROM jogos ORDER BY preco DESC LIMIT 1")
        jogo_caro = cursor.fetchone()
        
        info = f"""
📊 ESTATÍSTICAS DA LOJA

🎮 Total de Jogos: {total_jogos}
👥 Total de Clientes: {total_clientes}
💰 Total de Vendas: {total_vendas}
📈 Faturamento: R$ {faturamento:.2f}
💎 Jogo Mais Caro: {jogo_caro[0]} - R$ {jogo_caro[1]:.2f}

💹 Status: {'✅ Lucrativo' if faturamento > 0 else '⚠️ Em início'}
"""
        
        text_widget = tk.Text(janela, font=('Arial', 12), bg='#1a1a2e', fg='white', 
                             relief='flat', padx=20, pady=20)
        text_widget.pack(fill='both', expand=True, padx=15, pady=15)
        text_widget.insert('1.0', info)
        text_widget.config(state='disabled')
    
    # JANELA 9: Buscar Jogo
    def janela_busca(self):
        janela = self.criar_frame_padrao("🔍 Buscar Jogo", 500, 400)
        
        main_frame = tk.Frame(janela, bg='#1a1a2e')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        tk.Label(main_frame, text="Digite o nome do jogo:", 
                bg='#1a1a2e', fg='white', font=('Arial', 11)).pack(pady=10)
        
        busca_entry = tk.Entry(main_frame, width=30, font=('Arial', 12))
        busca_entry.pack(pady=10)
        
        tree = ttk.Treeview(main_frame, columns=('ID', 'Nome', 'Preço', 'Estoque'), show='headings', height=8)
        tree.pack(fill='both', expand=True, pady=10)
        
        for col in tree['columns']:
            tree.heading(col, text=col)
            tree.column(col, width=100)
        
        tree.column('Nome', width=200)
        
        def buscar():
            for item in tree.get_children():
                tree.delete(item)
            
            termo = f"%{busca_entry.get()}%"
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM jogos WHERE nome LIKE %s", (termo,))
            
            for jogo in cursor.fetchall():
                tree.insert('', 'end', values=jogo)
        
        tk.Button(main_frame, text="🔍 Buscar", command=buscar,
                 bg='#9370db', fg='white', font=('Arial', 10, 'bold')).pack(pady=10)
    
    # JANELA 10: Atualizar Preços
    def janela_atualizar_precos(self):
        janela = self.criar_frame_padrao("🔄 Atualizar Preços", 550, 450)
        
        tree = ttk.Treeview(janela, columns=('ID', 'Jogo', 'Preço Atual'), show='headings', height=10)
        tree.pack(fill='both', expand=True, padx=15, pady=15)
        
        for col in tree['columns']:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        tree.column('Jogo', width=250)
        
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, nome, preco FROM jogos")
        for jogo in cursor.fetchall():
            tree.insert('', 'end', values=jogo)
        
        # Formulário de atualização
        update_frame = tk.Frame(janela, bg='#1a1a2e')
        update_frame.pack(fill='x', padx=15, pady=10)
        
        tk.Label(update_frame, text="Novo Preço:", bg='#1a1a2e', fg='white').pack(side='left', padx=5)
        novo_preco = tk.Entry(update_frame, width=10, font=('Arial', 12))
        novo_preco.pack(side='left', padx=5)
        
        def atualizar():
            selected = tree.selection()
            if not selected:
                messagebox.showwarning("Aviso", "⚠️ Selecione um jogo!")
                return
            
            jogo_id = tree.item(selected[0])['values'][0]
            cursor.execute("UPDATE jogos SET preco = %s WHERE id = %s", (float(novo_preco.get()), jogo_id))
            self.conn.commit()
            messagebox.showinfo("Sucesso", "✅ Preço atualizado!")
            janela.destroy()
        
        tk.Button(update_frame, text="🔄 Atualizar Preço", command=atualizar,
                 bg='#8a2be2', fg='white', font=('Arial', 10, 'bold')).pack(side='left', padx=10)
    
    # JANELA 11: Relatório Financeiro
    def janela_financeiro(self):
        janela = self.criar_frame_padrao("📋 Relatório Financeiro", 500, 400)
        
        cursor = self.conn.cursor()
        
        # Faturamento por mês
        cursor.execute("""
            SELECT YEAR(data_venda), MONTH(data_venda), SUM(total) 
            FROM vendas 
            GROUP BY YEAR(data_venda), MONTH(data_venda) 
            ORDER BY YEAR(data_venda) DESC, MONTH(data_venda) DESC
        """)
        
        tree = ttk.Treeview(janela, columns=('Ano', 'Mês', 'Faturamento'), show='headings', height=10)
        tree.pack(fill='both', expand=True, padx=15, pady=15)
        
        for col in tree['columns']:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        for linha in cursor.fetchall():
            tree.insert('', 'end', values=linha)
    
    # JANELA 12: Configurações
    def janela_configuracoes(self):
        janela = self.criar_frame_padrao("⚙️ Configurações", 350, 250)
        
        main_frame = tk.Frame(janela, bg='#1a1a2e')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        tk.Button(main_frame, text="🔄 Testar Conexão BD", command=self.testar_conexao, 
                 bg='#6a11cb', fg='white', font=('Arial', 10, 'bold'),
                 width=20).pack(pady=10)
        
        tk.Button(main_frame, text="🗑️ Limpar Dados", command=self.limpar_dados,
                 bg='#ff4444', fg='white', font=('Arial', 10, 'bold'),
                 width=20).pack(pady=10)
        
        tk.Button(main_frame, text="💾 Backup", command=self.backup,
                 bg='#8a2be2', fg='white', font=('Arial', 10, 'bold'),
                 width=20).pack(pady=10)
    
    def testar_conexao(self):
        try:
            self.conn.ping(reconnect=True)
            messagebox.showinfo("Conexão", "✅ Conexão com BD OK!")
        except:
            messagebox.showerror("Erro", "❌ Erro na conexão!")
    
    def limpar_dados(self):
        if messagebox.askyesno("Confirmar", "⚠️ Limpar todos os dados?\nEsta ação não pode ser desfeita!"):
            cursor = self.conn.cursor()
            cursor.execute("DELETE FROM vendas")
            cursor.execute("DELETE FROM jogos")
            cursor.execute("DELETE FROM clientes")
            self.conn.commit()
            messagebox.showinfo("Sucesso", "✅ Dados limpos!")
    
    def backup(self):
        messagebox.showinfo("Backup", "📦 Funcionalidade de backup em desenvolvimento!")
    
    def executar(self):
        self.root.mainloop()

# Executar aplicação
if __name__ == "__main__":
    app = LojaGames()
    app.executar()