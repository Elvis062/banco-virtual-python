import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

# ======================================
# BANCO AGIEL - SISTEMA COMPLETO (APP)
# ======================================

clientes = {}
cliente_logado = None

# RELATÓRIO DO BANCO
entrada_total = 0.0
saida_total = 0.0


# ======================================
# FUNÇÕES
# ======================================

def cadastrar_cliente():
    nome = entry_nome.get()
    cpf = entry_cpf.get()

    if not nome or not cpf:
        messagebox.showwarning("Aviso", "Preencha todos os campos")
        return

    if cpf in clientes:
        messagebox.showerror("Erro", "Cliente já cadastrado")
        return

    clientes[cpf] = {
        "nome": nome,
        "saldo": 0.0,
        "extrato": []
    }

    atualizar_lista()
    entry_nome.delete(0, tk.END)
    entry_cpf.delete(0, tk.END)

    messagebox.showinfo("Sucesso", "Cliente cadastrado no Banco Agiel")


def selecionar_cliente(event):
    global cliente_logado

    selecionado = lista_clientes.get()

    if not selecionado:
        return

    cpf = selecionado.split(" - ")[0]
    cliente_logado = cpf

    atualizar_painel_cliente()


def atualizar_lista():
    lista_clientes["values"] = [
        f"{cpf} - {dados['nome']}" for cpf, dados in clientes.items()
    ]


def atualizar_painel_cliente():
    if not cliente_logado:
        return

    dados = clientes[cliente_logado]

    lbl_cliente.config(text=f"Cliente: {dados['nome']}")
    lbl_saldo.config(text=f"Saldo: R$ {dados['saldo']:.2f}")


def adicionar_valor():
    global entrada_total

    if not cliente_logado:
        messagebox.showwarning("Aviso", "Selecione um cliente")
        return

    try:
        valor = float(entry_valor.get())
    except:
        messagebox.showerror("Erro", "Valor inválido")
        return

    dados = clientes[cliente_logado]
    dados["saldo"] += valor

    entrada_total += valor

    data = datetime.now().strftime("%d/%m/%Y %H:%M")
    dados["extrato"].append(f"{data} - Depósito: R$ {valor:.2f}")

    atualizar_painel_cliente()
    entry_valor.delete(0, tk.END)


def sacar_valor():
    global saida_total

    if not cliente_logado:
        messagebox.showwarning("Aviso", "Selecione um cliente")
        return

    try:
        valor = float(entry_valor.get())
    except:
        messagebox.showerror("Erro", "Valor inválido")
        return

    dados = clientes[cliente_logado]

    if dados["saldo"] < valor:
        messagebox.showerror("Erro", "Saldo insuficiente")
        return

    dados["saldo"] -= valor

    saida_total += valor

    data = datetime.now().strftime("%d/%m/%Y %H:%M")
    dados["extrato"].append(f"{data} - Saque: R$ {valor:.2f}")

    atualizar_painel_cliente()
    entry_valor.delete(0, tk.END)


def ver_extrato():
    if not cliente_logado:
        messagebox.showwarning("Aviso", "Selecione um cliente")
        return

    dados = clientes[cliente_logado]

    janela = tk.Toplevel(app)
    janela.title("Extrato - Banco Agiel")
    janela.geometry("400x300")

    txt = tk.Text(janela)
    txt.pack(fill="both", expand=True)

    if not dados["extrato"]:
        txt.insert(tk.END, "Sem movimentações")
    else:
        for item in dados["extrato"]:
            txt.insert(tk.END, item + "\n")


def ver_relatorio():
    janela = tk.Toplevel(app)
    janela.title("Relatório Financeiro - Banco Agiel")
    janela.geometry("320x260")

    total_clientes = len(clientes)
    faturamento = entrada_total - saida_total

    tk.Label(janela, text="📊 Relatório do Banco", font=("Arial", 14, "bold")).pack(pady=10)

    tk.Label(janela, text=f"Clientes cadastrados: {total_clientes}").pack(pady=5)
    tk.Label(janela, text=f"Entrada total: R$ {entrada_total:.2f}").pack(pady=5)
    tk.Label(janela, text=f"Saída total: R$ {saida_total:.2f}").pack(pady=5)
    tk.Label(janela, text=f"Faturamento: R$ {faturamento:.2f}").pack(pady=5)


# ======================================
# LAYOUT
# ======================================

app = tk.Tk()
app.title("Banco Agiel")
app.geometry("700x500")
app.config(bg="#121212")

# -------- Título --------
lbl_titulo = tk.Label(
    app,
    text="🏦 Banco Agiel",
    font=("Arial", 22, "bold"),
    bg="#121212",
    fg="#8a2be2"
)
lbl_titulo.pack(pady=10)

# -------- Frame Cadastro --------
frame_cadastro = tk.Frame(app, bg="#1e1e1e", padx=10, pady=10)
frame_cadastro.pack(fill="x", padx=10, pady=5)

entry_nome = tk.Entry(frame_cadastro, width=25)
entry_nome.insert(0, "Nome do cliente")
entry_nome.grid(row=0, column=0, padx=5)

entry_cpf = tk.Entry(frame_cadastro, width=20)
entry_cpf.insert(0, "CPF")
entry_cpf.grid(row=0, column=1, padx=5)

btn_cadastrar = tk.Button(
    frame_cadastro,
    text="Cadastrar Cliente",
    bg="#8a2be2",
    fg="white",
    command=cadastrar_cliente
)
btn_cadastrar.grid(row=0, column=2, padx=5)

# -------- Lista Clientes --------
lista_clientes = ttk.Combobox(app, width=50)
lista_clientes.pack(pady=10)
lista_clientes.bind("<<ComboboxSelected>>", selecionar_cliente)

# -------- Painel Cliente --------
frame_cliente = tk.Frame(app, bg="#1e1e1e", padx=20, pady=20)
frame_cliente.pack(fill="x", padx=10, pady=10)

lbl_cliente = tk.Label(
    frame_cliente,
    text="Cliente: ---",
    font=("Arial", 16),
    bg="#1e1e1e",
    fg="white"
)
lbl_cliente.pack()

lbl_saldo = tk.Label(
    frame_cliente,
    text="Saldo: R$ 0.00",
    font=("Arial", 18, "bold"),
    bg="#1e1e1e",
    fg="#00ff9f"
)
lbl_saldo.pack(pady=10)

# -------- Operações --------
entry_valor = tk.Entry(app, width=20, font=("Arial", 14), justify="center")
entry_valor.pack(pady=5)

frame_botoes = tk.Frame(app, bg="#121212")
frame_botoes.pack(pady=10)

btn_depositar = tk.Button(
    frame_botoes,
    text="Depositar",
    width=15,
    bg="#4caf50",
    fg="white",
    command=adicionar_valor
)
btn_depositar.grid(row=0, column=0, padx=5)

btn_sacar = tk.Button(
    frame_botoes,
    text="Sacar",
    width=15,
    bg="#f44336",
    fg="white",
    command=sacar_valor
)
btn_sacar.grid(row=0, column=1, padx=5)

btn_extrato = tk.Button(
    app,
    text="Ver Extrato",
    width=20,
    bg="#2196f3",
    fg="white",
    command=ver_extrato
)
btn_extrato.pack(pady=10)

btn_relatorio = tk.Button(
    app,
    text="Ver Relatório do Banco",
    width=25,
    bg="#ff9800",
    fg="white",
    command=ver_relatorio
)
btn_relatorio.pack(pady=10)


app.mainloop()
