import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Bloco de Notas Simples")
janela.geometry("460x420")
janela.configure(bg="#2C3E50")
janela.resizable(False, False)

def obter_texto():
    """Função auxiliar para capturar o texto sem o caractere extra de quebra de linha"""
    return campo_texto.get("1.0", "end-1c")

def contar_palavras():
    """Conta palavras e caracteres do texto atual e exibe na tela"""
    conteudo = obter_texto().strip()

    if conteudo == "":
        messagebox.showwarning("Aviso", "Não há nada escrito na área de texto!")
        return

    palavras = len(conteudo.split())
    caracteres = len(obter_texto())

    messagebox.showinfo("Contagem", f"O texto possui:\n• {palavras} palavras\n• {caracteres} caracteres")

    label_status.config(text=f"Última contagem: {caracteres} caracteres")

def transformar_maiusculas():
    """Converte todo o texto atual para MAIÚSCULAS"""
    conteudo = obter_texto()

    if conteudo.strip() == "":
        messagebox.showwarning("Aviso", "Não há nada escrito na área de texto!")
        return

    texto_maiusculo = conteudo.upper()

    campo_texto.delete("1.0", "end")
    campo_texto.insert("1.0", texto_maiusculo)

def limpar_texto():
    """Apaga todo o conteúdo após a confirmação do usuário"""
    if obter_texto().strip() == "":
        campo_texto.delete("1.0", "end")
        return

    resposta = messagebox.askyesno("Confirmar", "Deseja apagar todo o texto?")
    if resposta:
        campo_texto.delete("1.0", "end")

def sair_programa():
    """Fecha o programa com segurança após confirmação"""
    resposta = messagebox.askyesno("Sair", "Deseja realmente fechar o bloco de notas?")
    if resposta:
        janela.destroy()

label_titulo = tk.Label(janela, text="📝 MINI BLOCO DE NOTAS", font=("Arial", 14, "bold"), fg="white", bg="#2C3E50")
label_titulo.pack(pady=10)

campo_texto = tk.Text(janela, width=50, height=12, font=("Arial", 11), wrap="word", bd=2, relief="groove")
campo_texto.pack(padx=20, pady=5)

frame_botoes = tk.Frame(janela, bg="#2C3E50")
frame_botoes.pack(pady=10)

btn_contar = tk.Button(frame_botoes, text="Contar Palavras", font=("Arial", 11), width=18, bg="#3498DB", fg="white", command=contar_palavras)
btn_contar.grid(row=0, column=0, padx=5, pady=5)

btn_maiusculas = tk.Button(frame_botoes, text="Maiúsculas", font=("Arial", 11), width=18, bg="#3498DB", fg="white", command=transformar_maiusculas)
btn_maiusculas.grid(row=0, column=1, padx=5, pady=5)

btn_limpar = tk.Button(frame_botoes, text="Limpar", font=("Arial", 11), width=18, bg="#95A5A6", fg="black", command=limpar_texto)
btn_limpar.grid(row=1, column=0, padx=5, pady=5)

btn_sair = tk.Button(frame_botoes, text="Sair", font=("Arial", 11, "bold"), width=18, bg="#E74C3C", fg="white", command=sair_programa)
btn_sair.grid(row=1, column=1, padx=5, pady=5)

label_status = tk.Label(janela, text="Última contagem: 0 caracteres", font=("Arial", 10, "italic"), fg="lightgray", bg="#2C3E50")
label_status.pack(side="bottom", pady=10)

janela.mainloop()