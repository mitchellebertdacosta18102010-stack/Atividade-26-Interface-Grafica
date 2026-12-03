import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("380x480")
janela.configure(bg="#2C3E50")
janela.resizable(False, False)


def ler_numeros():
    """Lê as caixas de texto, trata vírgulas e converte para float."""
    try:
        txt1 = campo_num1.get().strip().replace(",", ".")
        txt2 = campo_num2.get().strip().replace(",", ".")

        if txt1 == "" or txt2 == "":
            messagebox.showerror("Campos Vazios", "Por favor, preencha os dois campos numéricos!")
            return None

        n1 = float(txt1)
        n2 = float(txt2)
        return n1, n2

    except ValueError:
        messagebox.showerror("Erro de Digitação", "Por favor, insira apenas números válidos!")
        return None

def calcular(operacao):
    """Executa a operação matemática baseada no botão clicado."""
    valores = ler_numeros()
    if valores is None:
        return

    n1, n2 = valores
    resultado = 0
    simbolo = ""

    if operacao == "soma":
        resultado = n1 + n2
        simbolo = "+"
    elif operacao == "sub":
        resultado = n1 - n2
        simbolo = "-"
    elif operacao == "mult":
        resultado = n1 * n2
        simbolo = "×"
    elif operacao == "div":
        if n2 == 0:
            messagebox.showwarning("Divisão por Zero", "Não é possível dividir um número por zero!")
            return
        resultado = n1 / n2
        simbolo = "÷"
    elif operacao == "pot":
        resultado = n1 ** n2
        simbolo = "**"

    if resultado.is_integer():
        res_formatado = f"{int(resultado)}"
    else:
        res_formatado = f"{resultado:.4f}".rstrip('0').rstrip('.')

    label_resultado.config(text=f"Resultado: {res_formatado.replace('.', ',')}")
    label_historico.config(text=f"Última conta: {campo_num1.get()} {simbolo} {campo_num2.get()} = {res_formatado.replace('.', ',')}")

def limpar():
    """Reseta todos os campos e textos."""
    campo_num1.delete(0, tk.END)
    campo_num2.delete(0, tk.END)
    label_resultado.config(text="Resultado: -")
    label_historico.config(text="Última conta: n/a")

label_titulo = tk.Label(janela, text="🔢 CALCULADORA", font=("Arial", 16, "bold"), fg="white", bg="#2C3E50")
label_titulo.pack(pady=15)

label_num1 = tk.Label(janela, text="Número 1:", font=("Arial", 11), fg="lightgray", bg="#2C3E50")
label_num1.pack(anchor="w", padx=50)
campo_num1 = tk.Entry(janela, font=("Arial", 13), width=24)
campo_num1.pack(pady=5)

label_num2 = tk.Label(janela, text="Número 2:", font=("Arial", 11), fg="lightgray", bg="#2C3E50")
label_num2.pack(anchor="w", padx=50)
campo_num2 = tk.Entry(janela, font=("Arial", 13), width=24)
campo_num2.pack(pady=5)

frame_botoes = tk.Frame(janela, bg="#2C3E50")
frame_botoes.pack(pady=20)

btn_soma = tk.Button(frame_botoes, text="+", font=("Arial", 14, "bold"), width=5, bg="#3498DB", fg="white", command=lambda: calcular("soma"))
btn_soma.grid(row=0, column=0, padx=5, pady=5)

btn_sub = tk.Button(frame_botoes, text="-", font=("Arial", 14, "bold"), width=5, bg="#3498DB", fg="white", command=lambda: calcular("sub"))
btn_sub.grid(row=0, column=1, padx=5, pady=5)

btn_mult = tk.Button(frame_botoes, text="×", font=("Arial", 14, "bold"), width=5, bg="#3498DB", fg="white", command=lambda: calcular("mult"))
btn_mult.grid(row=1, column=0, padx=5, pady=5)

btn_div = tk.Button(frame_botoes, text="÷", font=("Arial", 14, "bold"), width=5, bg="#3498DB", fg="white", command=lambda: calcular("div"))
btn_div.grid(row=1, column=1, padx=5, pady=5)

btn_pot = tk.Button(frame_botoes, text="**", font=("Arial", 14, "bold"), width=12, bg="#E67E22", fg="white", command=lambda: calcular("pot"))
btn_pot.grid(row=2, column=0, columnspan=2, padx=5, pady=5)

frame_resultado = tk.Frame(janela, bg="#34495E", bd=2, relief="groove", width=280, height=130)
frame_resultado.pack_propagate(False)
frame_resultado.pack(pady=10)

label_resultado = tk.Label(frame_resultado, text="Resultado: -", font=("Arial", 13, "bold"), fg="#2ECC71", bg="#34495E")
label_resultado.pack(pady=8)

label_historico = tk.Label(frame_resultado, text="Última conta: n/a", font=("Arial", 10, "italic"), fg="lightgray", bg="#34495E")
label_historico.pack(pady=2)

btn_limpar = tk.Button(frame_resultado, text="Limpar", font=("Arial", 11), bg="#95A5A6", fg="black", width=12, command=limpar)
btn_limpar.pack(pady=8)

janela.mainloop()