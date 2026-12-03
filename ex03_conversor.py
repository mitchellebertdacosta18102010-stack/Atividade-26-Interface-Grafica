import tkinter as tk

janela = tk.Tk()
janela.title("Conversor de Temperatura")
janela.geometry("400x250")
janela.configure(bg="black")
janela.resizable(False, False)
def converter():
    try:
        texto = campo_celsius.get()
        texto_corrigido = texto.replace(",", ".")

        celsius = float(texto_corrigido)

        fahrenheit = celsius * 9 / 5 + 32

        resultado_label.config(text=f"{celsius:.1f} °C = {fahrenheit:.1f} °F")

    except ValueError:
        from tkinter import messagebox
        messagebox.showerror("Erro de Digitação", "Por favor, digite apenas números válidos!")
def limpar():
    campo_celsius.delete(0, tk.END)
    resultado_label.config(text="--")
def converter_f_para_c():
    try:
        texto = campo_celsius.get()
        texto_corrigido = texto.replace(",", ".")
        fahrenheit = float(texto_corrigido)

        celsius = (fahrenheit - 32) * 5 / 9

        resultado_label.config(text=f"{fahrenheit:.1f} °F = {celsius:.1f} °C")

    except ValueError:
        from tkinter import messagebox
        messagebox.showerror("Erro de Digitação", "Por favor, digite apenas números válidos!")

celsius_label = tk.Label(janela, text="Temperatura:", font=("Arial", 18), fg="lightgray", bg="black")
celsius_label.grid(row=0, column=0)
campo_celsius = tk.Entry(janela, font=("Arial", 18))
campo_celsius.grid(row=0, column=2)

botao_converter = tk.Button(janela, text="Converter", font=("Arial", 14), command=converter)
botao_converter.grid(row=1, column=0)

botao_limpar = tk.Button(janela, text="Limpar", font=("Arial", 14), command=limpar)
botao_limpar.grid(row=1, column=2)

botao_converter_inverso = tk.Button(janela, text="F p/ C", font=("Arial", 14), command=converter_f_para_c)
botao_converter_inverso.grid(row=1, column=1)


resultado_label = tk.Label(janela, text="-", font=("Arial", 16, "bold"), fg="cyan", bg="black")
resultado_label.grid(row=2, column=0, columnspan=2)

janela.mainloop()