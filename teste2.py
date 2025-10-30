import tkinter as tk
import math, random, time
import winsound
from PIL import Image, ImageTk, ImageDraw, ImageFilter
from tkinter import ttk, messagebox

# === JANELA PRINCIPAL ===
janela = tk.Tk()
janela.title("Roleta Interativa")
janela.geometry("950x600")
janela.resizable(False, False)

# --- CANVAS PRINCIPAL ---
canvas_frame = tk.Canvas(janela, width=950, height=600, highlightthickness=0)
canvas_frame.pack(fill="both", expand=True)

# --- FUNDO BORRADO COM OVERLAY (Transparência) ---
try:
    imagem_fundo = Image.open("Tigre.jpg").resize((950, 600), Image.Resampling.LANCZOS)
    imagem_fundo_blur = imagem_fundo.filter(ImageFilter.GaussianBlur(2))

    overlay = Image.new("RGBA", imagem_fundo_blur.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(overlay)
    
    # Retângulos da roleta e lista
    draw.rounded_rectangle([50, 80, 450, 480], radius=15, fill=(255, 255, 255, 120)) 
    draw.rounded_rectangle([500, 80, 900, 550], radius=15, fill=(255, 255, 255, 120))
    
    imagem_final = Image.alpha_composite(imagem_fundo_blur.convert("RGBA"), overlay)
    imagem_final_tk = ImageTk.PhotoImage(imagem_final)
    canvas_frame.imagem_fundo = imagem_final_tk
    canvas_frame.create_image(0, 0, anchor="nw", image=canvas_frame.imagem_fundo)

except FileNotFoundError:
    print("Aviso: Imagem 'Tigre.jpg' não encontrada. Usando fundo padrão.")

# === CORES DA ROLETA ===
cores_base = ["#ff4d4d", "#ff9933", "#33cc33", "#800080", "#ffff66", "#ffffff", "#66ccff", "#ff66cc", "#00cccc"]

# === CANVAS DA ROLETA ===
canvas_roleta = tk.Canvas(canvas_frame, width=340, height=340, bg="white", highlightthickness=0)
canvas_frame.create_window(70, 95, window=canvas_roleta, anchor="nw")

# === LISTA E CAMPOS ===
# Label instrução
label = tk.Label(canvas_frame, text="Adicione nomes à lista!", font=("Arial", 12, "bold"), fg="#555", bg="white")
canvas_frame.create_window(700, 95, window=label, anchor="n")

# Listbox
listbox = tk.Listbox(canvas_frame, width=45, height=12, font=("Arial", 11), relief="flat", bg="#ffffff")
canvas_frame.create_window(700, 260, window=listbox, anchor="center")

# Entry para adicionar nomes manualmente
entry = tk.Entry(canvas_frame, width=30, font=("Arial", 12))
canvas_frame.create_window(700, 350, window=entry, anchor="n")

# Entrys para início e fim de números
label_inicio = tk.Label(canvas_frame, text="Início:", font=("Arial", 10, "bold"), fg="#555", bg="white")
canvas_frame.create_window(580, 410, window=label_inicio, anchor="n")
entry_inicio = tk.Entry(canvas_frame, width=5, font=("Arial", 12))
canvas_frame.create_window(620, 410, window=entry_inicio, anchor="n")

label_fim = tk.Label(canvas_frame, text="Fim:", font=("Arial", 10, "bold"), fg="#555", bg="white")
canvas_frame.create_window(680, 410, window=label_fim, anchor="n")
entry_fim = tk.Entry(canvas_frame, width=5, font=("Arial", 12))
canvas_frame.create_window(710, 410, window=entry_fim, anchor="n")

# === FUNÇÕES ===
def desenhar_roleta(offset=0):
    canvas_roleta.delete("all")
    opcoes = list(listbox.get(0, "end"))
    n = len(opcoes)
    if n == 0:
        canvas_roleta.create_text(170, 170, text="Adicione nomes à lista!", font=("Arial", 13, "bold"), fill="#555")
        return

    angulo_setor = 360 / n
    centro = (170, 170)

    for i, opcao in enumerate(opcoes):
        cor = cores_base[i % len(cores_base)]
        start = i * angulo_setor + offset
        canvas_roleta.create_arc(30, 30, 310, 310, start=start, extent=angulo_setor, fill=cor, outline="black")
        angulo_texto = math.radians(start + angulo_setor / 2)
        x = centro[0] + math.cos(angulo_texto) * 90
        y = centro[1] - math.sin(angulo_texto) * 90
        canvas_roleta.create_text(x, y, text=opcao, font=("Arial", 10, "bold"), fill="black", angle=-(start + angulo_setor / 2 - 90))

    # Triângulo indicador
    canvas_roleta.create_polygon(165, 10, 175, 10, 170, 30, fill="black")

def atualizar_roleta():
    desenhar_roleta()

def adicionar():
    nome = entry.get().strip()
    if nome:
        listbox.insert("end", nome)
        entry.delete(0, "end")
        atualizar_roleta()

def remover():
    selecao = listbox.curselection()
    if selecao:
        listbox.delete(selecao)
        atualizar_roleta()

# Gira a roleta
def girar():
    opcoes = list(listbox.get(0, "end"))
    if not opcoes:
        return

    botao_girar.config(state="disabled")
    total_giros = random.randint(3, 6) * 360
    extra = random.randint(0, 359)
    destino = total_giros + extra
    velocidade = 30
    ang = 0

    while velocidade > 0:
        ang += velocidade
        desenhar_roleta(ang)
        canvas_roleta.update()
        try:
            winsound.Beep(800 + int(velocidade * 10), 30)
        except Exception:
            pass
        time.sleep(0.02)
        if ang < destino:
            if destino - ang < 720:
                velocidade -= 0.5
        else:
            break

    angulo_setor = 360 / len(opcoes)
    angulo_final = destino % 360
    indice_resultado = int(((angulo_final + 90) % 360) / angulo_setor)
    resultado_corrigido = (len(opcoes) - indice_resultado) % len(opcoes)
    escolha_final = opcoes[resultado_corrigido]

    canvas_roleta.create_text(170, 330, text=f"🎉 Resultado: {escolha_final} 🎉", font=("Arial", 13, "bold"), fill="#333")
    botao_girar.config(state="normal")

# Cria partições numéricas
def criar_particoes(inicio, fim):
    listbox.delete(0, "end")
    for i in range(inicio, fim + 1):
        listbox.insert("end", str(i))
    atualizar_roleta()

# Botão gerar números
def gerar_numeros():
    try:
        inicio = int(entry_inicio.get())
        fim = int(entry_fim.get())
        if inicio > fim:
            inicio, fim = fim, inicio
        criar_particoes(inicio, fim)
    except ValueError:
        messagebox.showerror("Erro", "Digite números válidos!")

# === BOTÕES ===
style = ttk.Style()
style.theme_use('clam')
style.configure('Rounded.TButton', relief='flat', background='#4CAF50', foreground='white', font=('Arial', 14, 'bold'))

botao_girar = ttk.Button(canvas_frame, text="🌀 Girar", command=girar, style='Rounded.TButton')
canvas_frame.create_window(260, 520, window=botao_girar, anchor="center")

botao_adicionar = tk.Button(canvas_frame, text="Adicionar", command=adicionar, bg="#4CAF50", fg="white", font=("Arial", 11, "bold"), relief="flat")
canvas_frame.create_window(640, 350, window=botao_adicionar, anchor="n")

botao_remover = tk.Button(canvas_frame, text="Remover", command=remover, bg="#e53935", fg="white", font=("Arial", 11, "bold"), relief="flat")
canvas_frame.create_window(760, 350, window=botao_remover, anchor="n")

botao_gerar = tk.Button(canvas_frame, text="Gerar Números", command=gerar_numeros, bg="#2196F3", fg="white", font=("Arial", 11, "bold"), relief="flat")
canvas_frame.create_window(760, 410, window=botao_gerar, anchor="n")

# === INICIAR ===
desenhar_roleta()
janela.mainloop()