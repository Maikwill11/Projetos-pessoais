#importing necessary libraries
import tkinter as tk
from tkinter import ttk
import sqlite3 as sqlite3
from tkinter import messagebox # importação da biblioteca messagebox do tkinter para exibir mensagens de alerta, erro ou informação em janelas pop-up. 
#Essa biblioteca é útil para fornecer feedback ao usuário sobre ações realizadas na interface gráfica, como erros de login, confirmações de ações ou informações importantes.

jane = tk.Tk() # cria uma janela principal usando a biblioteca tkinter
jane.title("Cosmo.cripted") # define o título da janela que aparecerá na barra
jane.geometry("1980x1080") # define o tamanho da janela (largura x altura) em pixels
jane.configure(bg="#FFFFFF") # define a cor de fundo da

jane.configure(bg="#DAD8D5") # define a cor de fundo da
label_bemvindo = tk.Label(jane, text=f"Cosmo versão Beta 1.0.01", font=("Arial", 14), bg="#DAD8D5")
label_bemvindo.pack(pady=20)

label_desenvolvido = tk.Label(jane, text=f"Developed by Maik Willian", font=("italic", 9), bg="#DAD8D5")
label_desenvolvido = tk.Label(
    jane,
    text="Developed by Maik Willian",
    font=("Italic", 10),
    bg="#DAD8D5"
)

label_desenvolvido.pack( anchor="sw", padx=10, pady=10)

#----------------------------------------------------------------------------------------
#LOGIN até linha 66
#Regras de login
nome = "Maik" #Usários autorizamos a utilizar o login
senha_correta = "2026" #senha correta para acesso ao sistema.
max_tentativas = 3
tentativas = 0

# Campo de login
jane.configure(bg="#DAD8D5") # define a cor de fundo da
label_nome = tk.Label(jane, text="Digite seu login:", font=("Arial", 14), bg="#DAD8D5")
label_nome.pack(padx=10)

entrada_nome = tk.Entry(jane, font=("Arial", 12), width=30)
entrada_nome.pack(padx=10)

label_senha = tk.Label(jane, text="Digite sua senha:", font=("Arial", 14), bg="#DAD8D5")
label_senha.pack(pady=20)

entrada_senha = tk.Entry(jane, font=("Arial", 12), width=30, show="*")
entrada_senha.pack(pady=10)

button_login = tk.Button(jane, text="Login", font=("Arial", 12), fg="blue", activebackground="#C3B4A2", height=2, width=15, command=lambda: verificar_login())
button_login.pack(pady=20)

def verificar_login():
    global tentativas
    usuario_digitado = entrada_nome.get()
    senha_digitada = entrada_senha.get()
    #caso campos vazios
    if usuario_digitado == "" or senha_digitada == "":
        messagebox.showwarning("Aviso", "O campo de login ou senha está vazio. Digite seu nome e senha.")
        return
    
    if usuario_digitado != nome:
        messagebox.showerror("Erro", "Nome de usuário inválido!")
        return
    
    if senha_digitada == senha_correta and usuario_digitado == nome:
        messagebox.showinfo("Acesso concedido!", f"Usuário: {usuario_digitado}")
        jane.destroy() # fecha a janela de login específica
        

        ARQUIVO = "dados.txt"

        def ler_dados():
            dados = []
            try:
                with open(ARQUIVO, "r", encoding="utf-8") as f:
                    for linha in f:
                        dados.append(linha.strip().split(";"))
            except FileNotFoundError:
                open(ARQUIVO, "w").close()
            return dados


        def salvar_dados(dados):
            with open(ARQUIVO, "w", encoding="utf-8") as f:
                for linha in dados:
                    f.write(";".join(linha) + "\n")


        def abrir_CRUD():     
            root = tk.Tk()
            root.geometry("1920x1080")
            root.title("Sistema Cosmos - ")
            label_bemvindo = tk.Label(root, text= f"Bem vindo Usuário: {usuario_digitado}\nVocê já pode fechar esta janela", font=("Arial", 11))
            label_bemvindo.pack(pady=18)


        # ------------------------
        # CRUD
        # ------------------------

        def criar():
            nome = entry_nome.get().strip()
            idade = entry_idade.get().strip()
            email = entry_email.get().strip()
            empresa = entry_empresa.get().strip()
            qtt = entry_qtt.get().strip()

            if not nome or not idade or not email or not empresa or not qtt:
                messagebox.showwarning("Aviso", "Preencha todos os campos")
                return

            registro = [nome, idade, email, empresa, qtt]

            with open(ARQUIVO, "a", encoding="utf-8") as f:
                f.write(";".join(registro) + "\n")

            atualizar_tabela()
            limpar_campos()

        def selecionar(event):
            item = tabela.selection()
            if item:
                valores = tabela.item(item, "values")

                entry_nome.delete(0, tk.END)
                entry_nome.insert(0, valores[0])

                entry_idade.delete(0, tk.END)
                entry_idade.insert(0, valores[1])

                entry_email.delete(0, tk.END)
                entry_email.insert(0, valores[2])

                entry_empresa.delete(0, tk.END)
                entry_empresa.insert(0, valores[3])

                entry_qtt.delete(0, tk.END)
                entry_qtt.insert(0, valores[4])


        def atualizar():
            item = tabela.selection()
            if not item:
                return

            index = tabela.index(item)

            dados = ler_dados()
            dados[index] = [
                entry_nome.get(),
                entry_idade.get(),
                entry_email.get(),
                entry_empresa.get(),
                entry_qtt.get()
            ]

            salvar_dados(dados)
            atualizar_tabela()
            limpar_campos()


        def deletar():
            item = tabela.selection()
            if not item:
                return

            index = tabela.index(item)

            dados = ler_dados()
            dados.pop(index)

            salvar_dados(dados)
            atualizar_tabela()
            limpar_campos()


        # ------------------------
        # Interface
        # ------------------------

        def atualizar_tabela():
            for i in tabela.get_children():
                tabela.delete(i)

            for linha in ler_dados():
                tabela.insert("", tk.END, values=linha)


        def limpar_campos():
            entry_nome.delete(0, tk.END)
            entry_idade.delete(0, tk.END)
            entry_email.delete(0, tk.END)
            entry_empresa.delete(0, tk.END)
            entry_qtt.delete(0, tk.END)


        root = tk.Tk()
        root.title("Cosmos Vendas")
        root.geometry("1920x1080")

        # ------------------------
        # Campos
        # ------------------------

        frame_form = tk.Frame(root)
        frame_form.pack(pady=10)

        tk.Label(frame_form, text="Vendedor").grid(row=0, column=0)
        entry_nome = tk.Entry(frame_form)
        entry_nome.grid(row=0, column=1)

        tk.Label(frame_form, text="Carteira").grid(row=1, column=0)
        entry_idade = tk.Entry(frame_form)
        entry_idade.grid(row=1, column=1)

        tk.Label(frame_form, text="Email").grid(row=2, column=0)
        entry_email = tk.Entry(frame_form)
        entry_email.grid(row=2, column=1)

        tk.Label(frame_form, text="Especialidade").grid(row=3, column=0)
        entry_empresa = tk.Entry(frame_form)
        entry_empresa.grid(row=3, column=1)

        tk.Label(frame_form, text="Faturamento").grid(row=4, column=0)
        entry_qtt = tk.Entry(frame_form)
        entry_qtt.grid(row=4, column=1)

        # ------------------------
        # Botões
        # ------------------------

        frame_botoes = tk.Frame(root)
        frame_botoes.pack(pady=10)

        tk.Button(frame_botoes, text="Criar", command=criar).grid(row=0, column=0, padx=5)
        tk.Button(frame_botoes, text="Atualizar", command=atualizar).grid(row=0, column=1, padx=5)
        tk.Button(frame_botoes, text="Deletar", command=deletar).grid(row=0, column=2, padx=5)
        tk.Button(frame_botoes, text="Limpar", command=limpar_campos).grid(row=0, column=3, padx=5)

        # ------------------------
        # Tabela
        # ------------------------

        colunas = ("Vendedor", "Carteira", "Email", "Especialidade", "Faturamento R$")

        tabela = ttk.Treeview(root, columns=colunas, show="headings")
        
        for col in colunas:
            tabela.heading(col, text=col)
            tabela.column(col, width=140)

        tabela.pack(fill="both", expand=True)

        tabela.bind("<<TreeviewSelect>>", selecionar)

        atualizar_tabela()

        root.mainloop()  #loop de janela

        #----------------------------------------------------------------------------------------
        

        
    if usuario_digitado != nome: # caso errar as 3 tentativas de por a senha
        tentativas += 1
        messagebox.showerror("Erro", f"Nome de usuário inválido! Tentativa {tentativas}/{max_tentativas}")
    elif senha_digitada != senha_correta:
        tentativas += 1
        messagebox.showerror("Erro", f"Senha incorreta! Tentativa {tentativas}/{max_tentativas}")
    


# implementação de vendedores como eu gostaria uns 40% depois por os clientes.
        root.mainloop()

jane.mainloop() 
