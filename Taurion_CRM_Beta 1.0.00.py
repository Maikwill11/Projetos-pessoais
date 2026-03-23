import tkinter as tk
from tkinter import messagebox
from tkinter import ttk # importação de estilos
import sqlite3
import datetime



janeAB9 = tk.Tk()
janeAB9.title("AB9")
janeAB9.geometry("1920x1080")  # tamanho ajustado para teste
janeAB9.minsize(400, 300)   
janeAB9.configure(bg="#EBEBEB")

style = ttk.Style()
style.theme_use('alt')                       # Temas: 'clam', 'alt', 'default', 'classic'

label_bemvindo = tk.Label(janeAB9, text=f"AB9 versão Beta 1.0.00", font=("Arial", 10), bg="#EBEBEB")
label_bemvindo.pack(pady=20)

# Campo de login
label_nome = tk.Label(janeAB9, text="Digite seu login:", font=("Arial", 14), bg="#EBEBEB")
label_nome.pack(pady=20)

entrada_nome = tk.Entry(janeAB9, font=("Arial", 12), width=30)
entrada_nome.pack(pady=10)

# Lista de usuários válidos
usuarios_validos = ["Maik", "Gomes"]

# Campo de senha
senha_correta = "AB"
label_senha = tk.Label(janeAB9, text="Digite sua senha:", font=("Arial", 14), bg="#EBEBEB")
label_senha.pack(pady=20)

entrada_senha = tk.Entry(janeAB9, font=("Arial", 12), width=30, show="*")
entrada_senha.pack(pady=10)

# Controle de tentativas
tentativas = 0
max_tentativas = 3

#def verificar_login() é a função responsável por verificar as credenciais de login do usuário. Ela compara o nome de usuário digitado com uma lista de usuários válidos e a senha digitada com a senha correta. 
# Se o login for bem-sucedido, uma mensagem de boas-vindas é exibida. Caso contrário, o número de tentativas é incrementado e mensagens de erro ou bloqueio são exibidas conforme necessário.
def verificar_login():
    global tentativas #global é usado para indicar que a variável tentativas é global, ou seja, pode ser acessada e modificada dentro da função verificar_login() e em todo o programa. Isso permite que a função atualize o número de tentativas de login mesmo após várias chamadas à função.
    usuario_digitado = entrada_nome.get()
    senha_digitada = entrada_senha.get()

    if usuario_digitado == "":
        messagebox.showwarning("Aviso", "O campo de login está vazio. Digite seu nome.")
        return

    if usuario_digitado not in usuarios_validos:
        messagebox.showerror("Erro", "Nome de usuário inválido!") #showerror é utilizado para exibir uma mensagem de erro em uma janela pop-up. 
        return

    if senha_digitada == senha_correta:
        messagebox.showinfo("Acesso", f"Olá, {usuario_digitado}! Bem-vindo à AB9!")
        if senha_correta == senha_correta:
            janeAB9.destroy()  # fecha a janela de login específica
    
        jane = tk.Tk()
        jane.geometry("1920x1080")
        jane.minsize(400, 300)   
        jane.title("AB9 - Bem-vindo")
        label_bemvindo = tk.Label(jane, text=f"Olá, {usuario_digitado}! Bem-vindo à AB9!", font=("Arial", 16))
        label_bemvindo.pack(pady=20)

        label_bemvindo.config(text=f"Olá, {usuario_digitado}! Bem-vindo \n \nAB9 a versão Beta 1.0.00")
        label_bemvindo.config(font=("Arial", 9), fg="BLACK") 
        label_bemvindo.pack(pady=20)

        # botaão que salva os dados do usuário em um arquivo de texto e data e hora de login
        label_data_hora = tk.Label(jane, text=f"Data e hora de login: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", font=("Arial", 10))
        label_data_hora.pack(pady=10)
        
        






       #gerar dados em um arquivo de texto, quando clicar em salvar o arquivo de dados vai estar na mesma pasta do programa, e o nome do arquivo é "dados_usuario.txt". O conteúdo do arquivo inclui o nome de usuário, a senha e uma mensagem de acesso concedido à AB9. O botão "Salvar dados em arquivo" é adicionado à janela e, quando clicado, exibe uma mensagem informando que os dados foram salvos.
        with open("dados_usuario.txt", "w") as arquivo:
            arquivo.write(f"Nome de usuário: {usuario_digitado}\n")
            arquivo.write(f"Senha: {senha_digitada}\n")
            arquivo.write("Acesso concedido à AB9\n")
            btn_arquivo = tk.Button(jane, text="Salvar dados em arquivo", font=("Arial", 12), fg="white", bg="#4CAF50",
                                  activebackground="#45a049", height=2, width=20, command=lambda: messagebox.showinfo("Dados Salvos", "Os dados do usuário foram salvos em 'dados_usuario.txt'"))
            btn_arquivo.pack(pady=20)
     

    else:
        tentativas += 1
        if tentativas >= max_tentativas:
            messagebox.showerror("Acesso negado", "Sistema bloqueado, contate um administrador.")
            jane.destroy()
        else:
            messagebox.showwarning("Erro", f"Senha incorreta. Tentativa {tentativas}/{max_tentativas}")

# Botão de login
btn_login = tk.Button(janeAB9, text="Login", font=("Arial", 12), fg="white", bg="#4CAF50",
                      activebackground="#45a049", height=2, width=15, command=verificar_login)
btn_login.pack(pady=20)








janeAB9.mainloop()