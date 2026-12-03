import tkinter as tk

janela = tk.Tk()
janela.title("Cartão de Visita")
janela.geometry("360x200")
janela.configure(bg="darkgray")
janela.resizable(False, False)

faixa_topo = tk.Frame(janela, bg="cyan", width=360, height=65)
faixa_topo.place(x=0, y=0)

nome_label = tk.Label(janela, text="Mitchell Ebert da Costa", font=("Arial", 18, "bold"), fg="lightgray", bg="cyan")
nome_label.place(x=20, y=30)

curso_label = tk.Label(janela, text="Módulo Técnico de Informática", font=("Arial", 12), fg="lightblue", bg="darkgray")
curso_label.place(x=20, y=80)

escola_label = tk.Label(janela, text="Escola Técnica Estadual Alberto Santos Dumont", font=("Arial", 12), fg="cyan", bg="darkgray")
escola_label.place(x=20, y=130)

fechar = tk.Button(janela, text="Fechar", command=janela.destroy)
fechar.place(x=150, y=180)

janela.mainloop()