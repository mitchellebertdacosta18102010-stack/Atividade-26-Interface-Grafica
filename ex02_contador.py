import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Contador de Cliques")
janela.geometry("500x500")
janela.resizable(False, False)

contador = 0
def aumentar():
    global contador
    contador += 1
    numero_label.config(text=str(contador))
    if contador >= 10:
        numero_label.config(fg="red")
    if contador == 10:
        messagebox.showinfo("Meta Atingida", "Você chegou a 10!")

numero_label = tk.Label(janela, text="0", font=("Arial", 60), fg="black")
numero_label.place(x=220, y=150)
botao_mais = tk.Button(janela, text="+1", font=("Arial", 18), command=aumentar)
botao_mais.place(x=220, y=260)
def zerar():
    global contador
    contador = 0
    numero_label.config(text=str(contador))
    numero_label.config(fg="black")
botao_zerar = tk.Button(janela, text="Zerar", font=("Arial", 16), command=zerar)
botao_zerar.place(x=220, y=320)

def diminuir():
    global contador
    if contador > 0:
        contador -= 1
        numero_label.config(text=str(contador))
        if contador < 10:
            numero_label.config(fg="black")
botao_menos = tk.Button(janela, text="-1", font=("Arial", 16), command=diminuir)
botao_menos.place(x=220, y=380)

janela.mainloop()