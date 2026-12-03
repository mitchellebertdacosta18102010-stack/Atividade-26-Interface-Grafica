import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Pedido de Lanchonete")
janela.geometry("380x480")
janela.configure(bg="#2C3E50")
janela.resizable(False, False)

var_hamburguer = tk.BooleanVar()
var_batata = tk.BooleanVar()
var_refri = tk.BooleanVar()
var_suco = tk.BooleanVar()
var_gorjeta = tk.BooleanVar()

def calcular_total():
    total = 0
    algum_marcado = False

    if var_hamburguer.get():
        total += 18.00
        algum_marcado = True
    if var_batata.get():
        total += 10.00
        algum_marcado = True
    if var_refri.get():
        total += 6.00
        algum_marcado = True
    if var_suco.get():
        total += 7.00
        algum_marcado = True

    if not algum_marcado:
        messagebox.showwarning("Aviso", "Por favor, selecione pelo menos um item do cardápio!")
        return

    if var_gorjeta.get():
        total += total * 0.10

    total_formatado = f"{total:.2f}".replace(".", ",")
    label_total.config(text=f"Total: R$ {total_formatado}")

def novo_pedido():
    var_hamburguer.set(False)
    var_batata.set(False)
    var_refri.set(False)
    var_suco.set(False)
    var_gorjeta.set(False)

    label_total.config(text="Total: R$ 0,00")

label_titulo = tk.Label(janela, text="🥪 CARDÁPIO LANCHONETE 🥤", font=("Arial", 14, "bold"), fg="white", bg="#2C3E50")
label_titulo.pack(pady=15)

frame_itens = tk.Frame(janela, bg="#2C3E50")
frame_itens.pack(pady=10, anchor="w", padx=50)

chk_hamburguer = tk.Checkbutton(frame_itens, text="Hambúrguer (R$ 18,00)", font=("Arial", 12), variable=var_hamburguer, fg="white", bg="#2C3E50", selectcolor="#34495E", activebackground="#2C3E50", activeforeground="white")
chk_hamburguer.pack(anchor="w", pady=5)

chk_batata = tk.Checkbutton(frame_itens, text="Batata frita (R$ 10,00)", font=("Arial", 12), variable=var_batata, fg="white", bg="#2C3E50", selectcolor="#34495E", activebackground="#2C3E50", activeforeground="white")
chk_batata.pack(anchor="w", pady=5)

chk_refri = tk.Checkbutton(frame_itens, text="Refrigerante (R$ 6,00)", font=("Arial", 12), variable=var_refri, fg="white", bg="#2C3E50", selectcolor="#34495E", activebackground="#2C3E50", activeforeground="white")
chk_refri.pack(anchor="w", pady=5)

chk_suco = tk.Checkbutton(frame_itens, text="Suco (R$ 7,00)", font=("Arial", 12), variable=var_suco, fg="white", bg="#2C3E50", selectcolor="#34495E", activebackground="#2C3E50", activeforeground="white")
chk_suco.pack(anchor="w", pady=5)

label_linha = tk.Label(janela, text="-----------------------------------------", fg="gray", bg="#2C3E50")
label_linha.pack(pady=5)

chk_gorjeta = tk.Checkbutton(janela, text="Adicionar gorjeta de 10%", font=("Arial", 11, "italic"), variable=var_gorjeta, fg="#E67E22", bg="#2C3E50", selectcolor="#34495E", activebackground="#2C3E50", activeforeground="#E67E22")
chk_gorjeta.pack(pady=5)

label_total = tk.Label(janela, text="Total: R$ 0,00", font=("Arial", 16, "bold"), fg="#2ECC71", bg="#2C3E50")
label_total.pack(pady=20)

botao_calcular = tk.Button(janela, text="Calcular Total", font=("Arial", 12, "bold"), bg="#2ECC71", fg="white", width=15, command=calcular_total)
botao_calcular.pack(pady=5)

botao_novo = tk.Button(janela, text="Novo Pedido", font=("Arial", 11), bg="#95A5A6", fg="black", width=15, command=novo_pedido)
botao_novo.pack(pady=5)

janela.mainloop()