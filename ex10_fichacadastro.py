import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Ficha de Cadastro de Aluno")
janela.geometry("640x540")
janela.configure(bg="#2C3E50")
janela.resizable(False, False)

var_nome = tk.StringVar()
var_turma = tk.StringVar()
var_periodo = tk.StringVar(value="")

interesses_dados = [
    ("Programação", tk.BooleanVar()),
    ("Redes", tk.BooleanVar()),
    ("Design", tk.BooleanVar())
]

var_regras = tk.BooleanVar()

def validar():
    """Realiza todas as validações obrigatórias exigidas no enunciado"""
    if var_nome.get().strip() == "":
        messagebox.showwarning("Validação", "O campo 'Nome Completo' não pode ficar vazio!")
        return False

    if var_turma.get() == "":
        messagebox.showwarning("Validação", "Por favor, selecione uma Turma!")
        return False

    if var_periodo.get() == "":
        messagebox.showwarning("Validação", "Por favor, selecione um Período (Manhã/Tarde/Noite)!")
        return False

    if not var_regras.get():
        messagebox.showwarning("Validação", "Você precisa ler e aceitar as regras para prosseguir!")
        return False

    return True

def cadastrar():
    """Processa o cadastro, exibe o resumo e adiciona à Listbox do Extra"""
    if not validar():
        return

    escolhidos = [nome for nome, var in interesses_dados if var.get()]
    resumo_interesses = ", ".join(escolhidos) if escolhidos else "Nenhum"

    nome_limpo = var_nome.get().strip()
    turma_escolhida = var_turma.get()

    texto_resumo = (
        f"✅ Aluno cadastrado com sucesso!\n\n"
        f"• Nome: {nome_limpo}\n"
        f"• Turma: {turma_escolhida}\n"
        f"• Período: {var_periodo.get()}\n"
        f"• Interesses: {resumo_interesses}"
    )

    messagebox.showinfo("Resumo do Cadastro", texto_resumo)

    lista_alunos.insert(tk.END, f"{nome_limpo} ({turma_escolhida})")

    limpar_campos()

def limpar_campos():
    """Reseta todos os componentes para o estado inicial padrão"""
    var_nome.set("")
    combo_turma.set("")
    var_periodo.set("")

    for nome, var in interesses_dados:
        var.set(False)

    var_regras.set(False)

def remover_selecionado():
    """Extra: Remove o aluno selecionado na Listbox lateral"""
    selecionado = lista_alunos.curselection()

    if not blackjack:
        if not selecionado:
            messagebox.showinfo("Remover", "Selecione um aluno da lista lateral para remover.")
            return

    lista_alunos.delete(selecionado)

def sair_programa():
    """Confirma o encerramento do sistema com o usuário"""
    if messagebox.askyesno("Sair", "Deseja realmente fechar o sistema de cadastro?"):
        janela.destroy()

label_top = tk.Label(janela, text="📋 SISTEMA DE CADASTRO ESCOLAR", font=("Arial", 14, "bold"), fg="white", bg="#2C3E50")
label_top.pack(pady=15)

container = tk.Frame(janela, bg="#2C3E50")
container.pack(fill="both", expand=True, padx=15)

frame_form = tk.LabelFrame(container, text=" Dados do Aluno ", font=("Arial", 10, "bold"), fg="white", bg="#2C3E50", padx=10, pady=10)
frame_form.pack(side="left", fill="both", expand=True, padx=5, pady=5)

tk.Label(frame_form, text="Nome Completo:", fg="lightgray", bg="#2C3E50", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w", pady=5)
entry_nome = tk.Entry(frame_form, textvariable=var_nome, font=("Arial", 11), width=25)
entry_nome.grid(row=0, column=1, sticky="w", pady=5, padx=5)

tk.Label(frame_form, text="Turma:", fg="lightgray", bg="#2C3E50", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky="w", pady=5)
combo_turma = ttk.Combobox(frame_form, textvariable=var_turma, values=["1MI", "1MA", "1ML"], state="readonly", font=("Arial", 10), width=10)
combo_turma.grid(row=1, column=1, sticky="w", pady=5, padx=5)

tk.Label(frame_form, text="Período:", fg="lightgray", bg="#2C3E50", font=("Arial", 10, "bold")).grid(row=2, column=0, sticky="nw", pady=5)
frame_radio = tk.Frame(frame_form, bg="#2C3E50")
frame_radio.grid(row=2, column=1, sticky="w", pady=5, padx=5)

tk.Radiobutton(frame_radio, text="Manhã", variable=var_periodo, value="Manhã", bg="#2C3E50", fg="white", selectcolor="#34495E").pack(anchor="w")
tk.Radiobutton(frame_radio, text="Tarde", variable=var_periodo, value="Tarde", bg="#2C3E50", fg="white", selectcolor="#34495E").pack(anchor="w")
tk.Radiobutton(frame_radio, text="Noite", variable=var_periodo, value="Noite", bg="#2C3E50", fg="white", selectcolor="#34495E").pack(anchor="w")

tk.Label(frame_form, text="Interesses:", fg="lightgray", bg="#2C3E50", font=("Arial", 10, "bold")).grid(row=3, column=0, sticky="nw", pady=5)
frame_check = tk.Frame(frame_form, bg="#2C3E50")
frame_check.grid(row=3, column=1, sticky="w", pady=5, padx=5)

for nome_int, var_int in interesses_dados:
    tk.Checkbutton(frame_check, text=nome_int, variable=var_int, bg="#2C3E50", fg="white", selectcolor="#34495E").pack(anchor="w")

chk_regras = tk.Checkbutton(frame_form, text="Li e aceito as regras da instituição.", variable=var_regras, font=("Arial", 9, "bold"), fg="#E67E22", bg="#2C3E50", selectcolor="#34495E")
chk_regras.grid(row=4, column=0, columnspan=2, pady=15, sticky="w")

frame_lista = tk.LabelFrame(container, text=" Alunos Cadastrados (Extra) ", font=("Arial", 10, "bold"), fg="white", bg="#2C3E50", padx=10, pady=10)
frame_lista.pack(side="right", fill="both", padx=5, pady=5)

lista_alunos = tk.Listbox(frame_lista, font=("Arial", 10), width=28, height=14, selectbackground="#3498DB")
lista_alunos.pack(pady=5)

btn_remover = tk.Button(frame_lista, text="Remover Selecionado", font=("Arial", 9), bg="#E74C3C", fg="white", command=remover_selecionado)
btn_remover.pack(fill="x", pady=5)

frame_botoes_sistema = tk.Frame(janela, bg="#2C3E50")
frame_botoes_sistema.pack(side="bottom", fill="x", pady=20)

btn_cadastrar = tk.Button(frame_botoes_sistema, text="Cadastrar", font=("Arial", 11, "bold"), bg="#2ECC71", fg="white", width=12, command=cadastrar)
btn_cadastrar.pack(side="left", padx=30)

btn_limpar = tk.Button(frame_botoes_sistema, text="Limpar Campos", font=("Arial", 11), bg="#95A5A6", fg="black", width=14, command=limpar_campos)
btn_limpar.pack(side="left", padx=15)

btn_sair = tk.Button(frame_botoes_sistema, text="Sair", font=("Arial", 11, "bold"), bg="#C0392B", fg="white", width=10, command=sair_programa)
btn_sair.pack(side="right", padx=30)

janela.mainloop()