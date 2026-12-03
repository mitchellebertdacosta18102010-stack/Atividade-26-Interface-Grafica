import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Lista de Compras")
janela.geometry("420x500")
janela.configure(bg="#1A1A1A")
janela.resizable(False, False)

def atualizar_total():
    """Atualiza o Label com a quantidade atual de itens na Listbox"""
    total = lista_box.size()
    total_label.config(text=f"Itens: {total}")

def adicionar_item():
    """Adiciona um novo item na lista com validações"""
    item = campo_item.get().strip()

    if item == "":
        messagebox.showwarning("Aviso", "O campo de digitação está vazio!")
        return

    itens_existentes = lista_box.get(0, tk.END)
    if item.lower() in [i.lower() for i in itens_existentes]:
        messagebox.showwarning("Item Repetido", f"O item '{item}' ya está na lista!")
        return

    lista_box.insert(tk.END, item)
    campo_item.delete(0, tk.END)
    atualizar_total()

def remover_item():
    """Remove apenas o item selecionado pelo usuário"""
    selecionado = lista_box.curselection()

    if not selecionado:
        messagebox.showinfo("Seleção Necessária", "Por favor, selecione um item na lista para remover.")
        return

    lista_box.delete(selecionado[0])
    atualizar_total()

def limpar_lista():
    """Apaga todos os itens após confirmação do usuário"""
    if lista_box.size() == 0:
        messagebox.showinfo("Lista Vazia", "Não há itens para apagar!")
        return

    resposta = messagebox.askyesno("Confirmar", "Deseja apagar todos os itens?")
    if resposta:
        lista_box.delete(0, tk.END)
        atualizar_total()

label_instrucao = tk.Label(janela, text="Item:", font=("Arial", 12, "bold"), fg="white", bg="#1A1A1A")
label_instrucao.grid(row=0, column=0, padx=10, pady=15, sticky="w")

campo_item = tk.Entry(janela, font=("Arial", 14), width=20)
campo_item.grid(row=0, column=1, padx=5, pady=15)

botao_adicionar = tk.Button(janela, text="Adicionar", font=("Arial", 11, "bold"), bg="#2ECC71", fg="white", width=10, command=adicionar_item)
botao_adicionar.grid(row=0, column=2, padx=10, pady=15)

lista_box = tk.Listbox(janela, font=("Arial", 12), width=38, height=12, selectbackground="#3498DB")
lista_box.grid(row=1, column=0, columnspan=3, padx=20, pady=10)

total_label = tk.Label(janela, text="Itens: 0", font=("Arial", 13, "bold"), fg="#3498DB", bg="#1A1A1A")
total_label.grid(row=2, column=0, columnspan=3, pady=5)

botao_remover = tk.Button(janela, text="Remover Selecionado", font=("Arial", 11), bg="#E74C3C", fg="white", width=18, command=remover_item)
botao_remover.grid(row=3, column=0, columnspan=2, padx=20, pady=15, sticky="w")

botao_limpar = tk.Button(janela, text="Limpar Lista", font=("Arial", 11), bg="#95A5A6", fg="black", width=14, command=limpar_lista)
botao_limpar.grid(row=3, column=1, columnspan=2, padx=20, pady=15, sticky="e")

janela.mainloop()