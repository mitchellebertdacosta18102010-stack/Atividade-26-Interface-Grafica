import tkinter as tk

janela = tk.Tk()
janela.title("Mudando o Visual")
janela.geometry("400x520")
janela.configure(bg="lightblue")
janela.resizable(False, False)

var_cor = tk.StringVar(value="lightblue")
var_tamanho = tk.IntVar(value=12)
var_negrito = tk.BooleanVar(value=False)

def aplicar_visual():
    """Lê todas as variáveis de controle e aplica as alterações na mesma hora"""
    cor_atual = var_cor.get()
    tam_atual = var_tamanho.get()

    estilo_fonte = "bold" if var_negrito.get() else "normal"

    janela.configure(bg=cor_atual)
    frame_cores.configure(bg=cor_atual)
    frame_tamanhos.configure(bg=cor_atual)

    label_exemplo.configure(bg=cor_atual, font=("Arial", tam_atual, estilo_fonte))

    label_titulo_cor.configure(bg=cor_atual)
    label_titulo_tam.configure(bg=cor_atual)
    label_status.configure(bg=cor_atual)

    label_status.configure(text=f"Cor: {cor_atual}  ·  Letra: {tam_atual}")

def restaurar_padrao():
    """Volta as configurações da tela para os valores padrão iniciais"""
    var_cor.set("lightblue")
    var_tamanho.set(12)
    var_negrito.set(False)
    aplicar_visual()

label_exemplo = tk.Label(janela, text="Este é o meu texto", font=("Arial", 12), bg="lightblue", fg="black")
label_exemplo.pack(pady=30)

label_titulo_cor = tk.Label(janela, text="Escolha a Cor de Fundo:", font=("Arial", 11, "bold"), bg="lightblue", fg="black")
label_titulo_cor.pack(anchor="w", padx=40, pady=5)

frame_cores = tk.Frame(janela, bg="lightblue")
frame_cores.pack(anchor="w", padx=60, pady=5)

rb_azul = tk.Radiobutton(frame_cores, text="Azul claro", variable=var_cor, value="lightblue", command=aplicar_visual, bg="lightblue", activebackground="lightblue")
rb_azul.pack(anchor="w")

rb_verde = tk.Radiobutton(frame_cores, text="Verde claro", variable=var_cor, value="lightgreen", command=aplicar_visual, bg="lightblue", activebackground="lightblue")
rb_verde.pack(anchor="w")

rb_amarelo = tk.Radiobutton(frame_cores, text="Amarelo", variable=var_cor, value="lightyellow", command=aplicar_visual, bg="lightblue", activebackground="lightblue")
rb_amarelo.pack(anchor="w")

rb_rosa = tk.Radiobutton(frame_cores, text="Rosa", variable=var_cor, value="pink", command=aplicar_visual, bg="lightblue", activebackground="lightblue")
rb_rosa.pack(anchor="w")

label_titulo_tam = tk.Label(janela, text="Escolha o Tamanho da Letra:", font=("Arial", 11, "bold"), bg="lightblue", fg="black")
label_titulo_tam.pack(anchor="w", padx=40, pady=15)

frame_tamanhos = tk.Frame(janela, bg="lightblue")
frame_tamanhos.pack(anchor="w", padx=60, pady=5)

rb_pequena = tk.Radiobutton(frame_tamanhos, text="Pequena (12)", variable=var_tamanho, value=12, command=aplicar_visual, bg="lightblue", activebackground="lightblue")
rb_pequena.pack(anchor="w")

rb_media = tk.Radiobutton(frame_tamanhos, text="Média (16)", variable=var_tamanho, value=16, command=aplicar_visual, bg="lightblue", activebackground="lightblue")
rb_media.pack(anchor="w")

rb_grande = tk.Radiobutton(frame_tamanhos, text="Grande (22)", variable=var_tamanho, value=22, command=aplicar_visual, bg="lightblue", activebackground="lightblue")
rb_grande.pack(anchor="w")

chk_negrito = tk.Checkbutton(janela, text="Texto em Negrito", variable=var_negrito, command=aplicar_visual, font=("Arial", 10, "bold"), bg="lightblue", activebackground="lightblue")
chk_negrito.pack(pady=15)

label_status = tk.Label(janela, text="Cor: lightblue  ·  Letra: 12", font=("Courier New", 11, "bold"), bg="lightblue", fg="#2C3E50")
label_status.pack(pady=15)

botao_restaurar = tk.Button(janela, text="Restaurar", font=("Arial", 11), bg="#95A5A6", fg="black", width=12, command=restaurar_padrao)
botao_restaurar.pack(pady=5)

aplicar_visual()

janela.mainloop()