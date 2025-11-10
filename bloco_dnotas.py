import tkinter as tk
from tkinter import filedialog

# 📝 Bloco de Notas Simples
# Desenvolvido em Python com Tkinter

# -----------------------------
# Configuração da janela
# -----------------------------
janela = tk.Tk()
janela.title("📝 Bloco de notas simples")
janela.geometry("500x500")
janela.config(bg="#f2f2f2")  # Cor de fundo cinza claro
janela.resizable(False, False)  # Impede redimensionar a janela

# Ícone (opcional)
try:
    janela.iconbitmap("icone.ico")  # Coloque o arquivo .ico na mesma pasta
except Exception:
    pass  # Ignora caso o ícone não exista

# -----------------------------
# Título principal
# -----------------------------
titulo = tk.Label(
    janela,
    text="Bloco de notas Simples",
    font=("Helvetica", 16, "bold"),
    bg="#f2f2f2",
    fg="#333"
)
titulo.pack(pady=10)

# -----------------------------
# Caixa de texto principal
# -----------------------------
texto = tk.Text(
    janela,
    height=15,
    width=55,
    font=("Arial", 12),
    bg="#ffffff",
    fg="#000000",
    relief="groove",
    borderwidth=2
)
texto.pack(pady=10)

# -----------------------------
# Label de status
# -----------------------------
label = tk.Label(
    janela,
    text="Digite seu texto acima e clique em salvar!",
    font=("Arial", 10),
    bg="#f2f2f2",
    fg="#555"
)
label.pack()

# -----------------------------
# Campo de nome do arquivo
# -----------------------------
entrada_nome = tk.Entry(
    janela,
    width=40,
    font=("Arial", 10),
    relief="solid",
    borderwidth=1
)
entrada_nome.insert(0, "meu_texto.txt")
entrada_nome.pack(pady=8)

# -----------------------------
# Funções
# -----------------------------
def salvar_texto():
    nome_arquivo = entrada_nome.get()
    conteudo = texto.get("1.0", tk.END)
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write(conteudo)
    label.config(
        text=f"Arquivo '{nome_arquivo}' salvo com sucesso!", fg="green"
    )


def limpar_texto():
    texto.delete("1.0", tk.END)
    label.config(text="Texto limpo!", fg="#555")


def abrir_arquivo():
    caminho = filedialog.askopenfilename(
        title="Abrir arquivo de texto",
        filetypes=[("Arquivos de texto", "*.txt")]
    )

    if caminho:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read()
        texto.delete("1.0", tk.END)
        texto.insert(tk.END, conteudo)
        entrada_nome.delete(0, tk.END)
        entrada_nome.insert(0, caminho.split("/")[-1])
        label.config(
            text=f"Arquivo '{caminho.split('/')[-1]}' aberto com sucesso!",
            fg="green"
        )

# -----------------------------
# Botões
# -----------------------------
frame_botoes = tk.Frame(janela, bg="#f2f2f2")
frame_botoes.pack(pady=15)

botao_abrir = tk.Button(
    frame_botoes,
    text="📂 Abrir",
    command=abrir_arquivo,
    font=("Arial", 11, "bold"),
    bg="#2196F3",
    fg="white",
    relief="raised",
    borderwidth=2
)
botao_abrir.pack(side="left", padx=10)

botao_salvar = tk.Button(
    frame_botoes,
    text="💾 Salvar",
    command=salvar_texto,
    font=("Arial", 11, "bold"),
    bg="#4CAF50",
    fg="white",
    relief="raised",
    borderwidth=2
)
botao_salvar.pack(side="left", padx=10)

botao_limpar = tk.Button(
    frame_botoes,
    text="🧹 Limpar",
    command=limpar_texto,
    font=("Arial", 11, "bold"),
    bg="#f44336",
    fg="white",
    relief="raised",
    borderwidth=2
)
botao_limpar.pack(side="left", padx=10)

# -----------------------------
# Iniciar o aplicativo
# -----------------------------
janela.mainloop()
