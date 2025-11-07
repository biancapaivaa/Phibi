import tkinter as tk
from tkinter import messagebox, scrolledtext
try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("⚠️ Aviso: PIL não instalado. O chat funcionará sem ícones.")
import time
import threading
import traceback

# --- Credenciais de login ---
USER = "Bianca"
PASSWORD = "1234"

# --- Cores ---
rosa_claro = "#ffb6c1"
rosa_escuro = "#ff69b4"
cinza_claro = "#f0f0f0"
preto = "#1c1c1c"
branco = "#ffffff"

# --- Função de respostas simuladas (IA local) ---
def gerar_resposta(mensagem):
    mensagem = mensagem.lower()
    if "python" in mensagem:
        return "Python é uma linguagem poderosa e usada em IA, web e automação!"
    elif "html" in mensagem:
        return "HTML é a base da web — estrutura o conteúdo das páginas!"
    elif "css" in mensagem:
        return "CSS é usado para estilizar páginas web — como este tema rosa!"
    elif "java" in mensagem:
        return "Java é uma linguagem robusta, muito usada em sistemas corporativos."
    elif "banco de dados" in mensagem or "sql" in mensagem:
        return "Bancos de dados armazenam informações de forma estruturada. SQL é essencial!"
    elif "tkinter" in mensagem:
        return "Tkinter é a biblioteca padrão do Python para interfaces gráficas."
    elif "api" in mensagem:
        return "APIs permitem a comunicação entre sistemas — são fundamentais no desenvolvimento moderno."
    else:
        return "Desculpe, só posso responder sobre assuntos de Desenvolvimento de Sistemas."

# --- Janela de Login ---
def tela_login():
    login = tk.Tk()
    login.title("Login - Phibi IA")
    login.geometry("350x300")
    login.config(bg=rosa_claro)
    login.resizable(False, False)

    tk.Label(login, text="LOGIN", bg=rosa_claro, fg=preto, font=("Gotham", 20, "bold")).pack(pady=10)
    tk.Label(login, text="Usuário:", bg=rosa_claro, fg=preto, font=("Gotham", 12)).pack(pady=5)
    entrada_usuario = tk.Entry(login, width=25, font=("Gotham", 12))
    entrada_usuario.pack()

    tk.Label(login, text="Senha:", bg=rosa_claro, fg=preto, font=("Gotham", 12)).pack(pady=5)
    entrada_senha = tk.Entry(login, width=25, show="*", font=("Gotham", 12))
    entrada_senha.pack()

    def validar_login():
        usuario_digitado = entrada_usuario.get()  # CORRIGIDO: indentação
        senha_digitada = entrada_senha.get()      # CORRIGIDO: indentação

        if usuario_digitado == USER and senha_digitada == PASSWORD:
            try:
                login.destroy()  # Fecha a tela de login
                tela_chat(usuario_digitado)  # Abre o chat
            except Exception as e:
                import traceback
                traceback.print_exc()
                messagebox.showerror("Erro", f"Ocorreu um erro ao abrir o chat:\n{e}")
        else:
            messagebox.showerror("Erro", "Usuário ou senha incorretos!")

    tk.Button(login, text="Entrar", command=validar_login, bg=rosa_escuro, fg=branco,
              font=("Gotham", 12, "bold"), relief="flat", width=10).pack(pady=20)

    login.mainloop()

# --- Janela principal do Chat ---
def tela_chat(usuario_nome):
    root = tk.Tk()
    root.title("Phibi IA - Desenvolvimento de Sistemas")
    root.geometry("600x500")
    root.config(bg=branco)

    tema_escuro = False

    # Tenta carregar os ícones, se existirem
    try:
        if PIL_AVAILABLE:
            user_img = ImageTk.PhotoImage(Image.open("user_icon.png").resize((30, 30)))
            bot_img = ImageTk.PhotoImage(Image.open("bot_icon.png").resize((30, 30)))
        else:
            user_img = None
            bot_img = None
    except Exception:
        user_img = None
        bot_img = None
        print("⚠️ Aviso: ícones não encontrados. O chat funcionará sem eles.")

    # Caixa de conversa
    chat_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Gotham", 11), bg=cinza_claro, fg=preto)
    chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
    chat_box.config(state=tk.DISABLED)

    # Entrada
    entrada = tk.Entry(root, font=("Gotham", 12))
    entrada.pack(side=tk.LEFT, fill=tk.X, padx=10, pady=10, expand=True)

    def enviar_mensagem():
        mensagem = entrada.get().strip()
        if not mensagem:
            return
        entrada.delete(0, tk.END)
        chat_box.config(state=tk.NORMAL)
        chat_box.insert(tk.END, f"🧑 {usuario_nome}:\n{mensagem}\n\n")
        chat_box.config(state=tk.DISABLED)
        chat_box.yview(tk.END)
        threading.Thread(target=simular_resposta, args=(mensagem,)).start()

    def simular_resposta(msg):
        time.sleep(1)
        resposta = gerar_resposta(msg)
        chat_box.config(state=tk.NORMAL)
        chat_box.insert(tk.END, f"🤖 Phibi:\n{resposta}\n\n")
        chat_box.config(state=tk.DISABLED)
        chat_box.yview(tk.END)

    def limpar_chat():
        chat_box.config(state=tk.NORMAL)
        chat_box.delete(1.0, tk.END)
        chat_box.config(state=tk.DISABLED)

    def alternar_tema():
        nonlocal tema_escuro
        tema_escuro = not tema_escuro
        if tema_escuro:
            root.config(bg=preto)
            chat_box.config(bg="#2e2e2e", fg=branco)
            entrada.config(bg="#3b3b3b", fg=branco, insertbackground=branco)
        else:
            root.config(bg=branco)
            chat_box.config(bg=cinza_claro, fg=preto)
            entrada.config(bg=branco, fg=preto, insertbackground=preto)

    tk.Button(root, text="Enviar", command=enviar_mensagem, bg=rosa_escuro, fg=branco,
              font=("Gotham", 11, "bold"), relief="flat").pack(side=tk.LEFT, padx=5)
    tk.Button(root, text="Limpar", command=limpar_chat, bg=rosa_escuro, fg=branco,
              font=("Gotham", 11, "bold"), relief="flat").pack(side=tk.LEFT, padx=5)
    tk.Button(root, text="Alternar Tema", command=alternar_tema, bg=rosa_escuro, fg=branco,
              font=("Gotham", 11, "bold"), relief="flat").pack(side=tk.LEFT, padx=5)

    root.mainloop()

# --- Início do programa ---
if __name__ == "__main__":
    tela_login()