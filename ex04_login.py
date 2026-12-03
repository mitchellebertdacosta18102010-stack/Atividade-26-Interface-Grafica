import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Tela de Login")
janela.geometry("350x200")
janela.configure(bg="black")
janela.resizable(False, False)

tentativas = 0

usuario_label = tk.Label(janela, text="Usuário:", font=("Arial", 14), fg="lightgray", bg="black")
usuario_label.grid(row=0, column=0)

campo_usuario = tk.Entry(janela, font=("Arial", 14))
campo_usuario.grid(row=0, column=1)

senha_label = tk.Label(janela, text="Senha:", font=("Arial", 14), fg="lightgray", bg="black")
senha_label.grid(row=1, column=0)

campo_senha = tk.Entry(janela, font=("Arial", 14), show="*")
campo_senha.grid(row=1, column=1)

def verificar_login():
    global tentativas

    usuario = campo_usuario.get()
    senha = campo_senha.get()

    if usuario == "" or senha == "":
        messagebox.showwarning("Aviso", "Por favor, preencha todos os campos!")
    elif usuario == "aluno" and senha == "1234":
        messagebox.showinfo("Sucesso", "Bem vindo(a), aluno!")
        janela.destroy()
    else:
        tentativas +=1

        if tentativas >= 3:
            messagebox.showerror("Bloqueado", "Limite de tentativas excedido!")
        else:
            messagebox.showerror("Erro", f"Usuário ou senha incorretos! Tentativa {tentativas} de 3")
def limpar():
    campo_usuario.delete(0, tk.END)
    campo_senha.delete(0, tk.END)

botao_entrar = tk.Button(janela, text="Entrar", font=("Arial", 12), command=verificar_login)
botao_entrar.grid(row=2, column=0)

botao_limpar = tk.Button(janela, text="Limpar", font=("Arial", 12), command=limpar)
botao_limpar.grid(row=2, column=1)

janela.mainloop()