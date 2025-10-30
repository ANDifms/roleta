import tkinter as tk
import math, random, time, winsound
from PIL import Image, ImageTk, ImageDraw, ImageFilter, ImageFont
from tkinter import messagebox

# ----------------------------------------------------------------------
# CONFIGURAÇÕES DE LAYOUT
CENTRO_X_DIREITA = 700

# Novas posições para evitar sobreposição
Y_ENTRY_NOME = 380
Y_BOTOES_NOME = 420
Y_CAMPOS_NUM = 470
Y_BOTAO_NUM = 470

# Botões arredondados
LARGURA_GIRAR = 150
ALTURA_GIRAR = 45
LARGURA_A_R = 100
ALTURA_A_R = 30
LARGURA_GERAR = 130
RAIO_BTN = 8

COR_VERDE = '#4CAF50'
COR_VERDE_HOVER = '#388E3C'
COR_VERMELHO = '#e53935'
COR_VERMELHO_HOVER = '#c62828'
COR_AZUL = '#2196F3'
COR_AZUL_HOVER = '#1976D2'

# ----------------------------------------------------------------------
# Função para criar botões arredondados
def criar_botao_arredondado(largura, altura, raio, cor_fundo, texto, cor_texto):
    img = Image.new('RGBA', (largura, altura), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([0, 0, largura, altura], radius=raio, fill=cor_fundo)
    try:
        font = ImageFont.truetype("arial.ttf", 15)
    except IOError:
        font = ImageFont.load_default()
    try:
        bbox = draw.textbbox((0,0), texto, font=font)
        text_w = bbox[2] - bbox[0]
        text_h = bbox[3] - bbox[1]
    except AttributeError:
        text_w, text_h = draw.textsize(texto, font=font)
    x = (largura - text_w)/2
    y = (altura - text_h)/2 - 2
    draw.text((x,y), texto, font=font, fill=cor_texto)
    return ImageTk.PhotoImage(img)

# ----------------------------------------------------------------------
# JANELA PRINCIPAL
janela = tk.Tk()
janela.title("Roleta Interativa")
janela.geometry("950x600")
janela.resizable(False, False)

# ----------------------------------------------------------------------
# Geração das imagens dos botões
img_girar_normal = criar_botao_arredondado(LARGURA_GIRAR, ALTURA_GIRAR, RAIO_BTN, COR_VERDE, "🌀 Girar", "white")
img_girar_hover = criar_botao_arredondado(LARGURA_GIRAR, ALTURA_GIRAR, RAIO_BTN, COR_VERDE_HOVER, "🌀 Girar", "white")

img_adicionar_normal = criar_botao_arredondado(LARGURA_A_R, ALTURA_A_R, RAIO_BTN, COR_VERDE, "Adicionar", "white")
img_adicionar_hover = criar_botao_arredondado(LARGURA_A_R, ALTURA_A_R, RAIO_BTN, COR_VERDE_HOVER, "Adicionar", "white")

img_remover_normal = criar_botao_arredondado(LARGURA_A_R, ALTURA_A_R, RAIO_BTN, COR_VERMELHO, "Remover", "white")
img_remover_hover = criar_botao_arredondado(LARGURA_A_R, ALTURA_A_R, RAIO_BTN, COR_VERMELHO_HOVER, "Remover", "white")

img_gerar_normal = criar_botao_arredondado(LARGURA_GERAR, ALTURA_A_R, RAIO_BTN, COR_AZUL, "Gerar Números", "white")
img_gerar_hover = criar_botao_arredondado(LARGURA_GERAR, ALTURA_A_R, RAIO_BTN, COR_AZUL_HOVER, "Gerar Números", "white")

# ----------------------------------------------------------------------
# CANVAS PRINCIPAL
canvas_frame = tk.Canvas(janela, width=950, height=600, highlightthickness=0)
canvas_frame.pack(fill="both", expand=True)

# --- FUNDO BORRADO COM OVERLAY ---
try:
    imagem_fundo = Image.open("Tigre.jpg").resize((950,600), Image.Resampling.LANCZOS)
    imagem_fundo_blur = imagem_fundo.filter(ImageFilter.GaussianBlur(2))
    overlay = Image.new("RGBA", imagem_fundo_blur.size, (255,255,255,0))
    draw = ImageDraw.Draw(overlay)
    draw.rounded_rectangle([50,80,450,480], radius=15, fill=(255,255,255,120))
    draw.rounded_rectangle([500,80,900,550], radius=15, fill=(255,255,255,120))
    imagem_final = Image.alpha_composite(imagem_fundo_blur.convert("RGBA"), overlay)
    imagem_final_tk = ImageTk.PhotoImage(imagem_final)
    canvas_frame.imagem_fundo = imagem_final_tk
    canvas_frame.create_image(0,0, anchor="nw", image=imagem_final_tk)
except FileNotFoundError:
    print("Aviso: Imagem 'Tigre.jpg' não encontrada.")

# ----------------------------------------------------------------------
# CORES DA ROLETA
cores_base = ["#ff4d4d", "#ff9933", "#33cc33", "#800080", "#ffff66", "#ffffff", "#66ccff", "#ff66cc", "#00cccc"]

# CANVAS DA ROLETA
canvas_roleta = tk.Canvas(canvas_frame, width=340, height=340, bg="white", highlightthickness=0)
canvas_frame.create_window(70,95, window=canvas_roleta, anchor="nw")

# Lista e entradas
label = tk.Label(canvas_frame, text="Adicione nomes à lista!", font=("Arial",12,"bold"), fg="#555", bg="white")
canvas_frame.create_window(CENTRO_X_DIREITA, 95, window=label, anchor="n")

listbox = tk.Listbox(canvas_frame, width=45, height=12, font=("Arial",11), relief="flat", bg="#ffffff", highlightthickness=0)
canvas_frame.create_window(CENTRO_X_DIREITA, 260, window=listbox, anchor="center")

entry = tk.Entry(canvas_frame, width=30, font=("Arial",12), highlightthickness=0, relief="flat")
canvas_frame.create_window(CENTRO_X_DIREITA, Y_ENTRY_NOME, window=entry, anchor="n")

# Entrys numéricos
X_INICIO = CENTRO_X_DIREITA - 80
X_FIM = CENTRO_X_DIREITA + 10

label_inicio = tk.Label(canvas_frame, text="Início:", font=("Arial",10,"bold"), fg="#555", bg="white")
canvas_frame.create_window(X_INICIO, Y_CAMPOS_NUM, window=label_inicio, anchor="n")
entry_inicio = tk.Entry(canvas_frame, width=5, font=("Arial",12), highlightthickness=0, relief="flat")
canvas_frame.create_window(X_INICIO+30, Y_CAMPOS_NUM, window=entry_inicio, anchor="n")

label_fim = tk.Label(canvas_frame, text="Fim:", font=("Arial",10,"bold"), fg="#555", bg="white")
canvas_frame.create_window(X_FIM, Y_CAMPOS_NUM, window=label_fim, anchor="n")
entry_fim = tk.Entry(canvas_frame, width=5, font=("Arial",12), highlightthickness=0, relief="flat")
canvas_frame.create_window(X_FIM+30, Y_CAMPOS_NUM, window=entry_fim, anchor="n")

# ----------------------------------------------------------------------
# FUNÇÕES DA ROLETA
def desenhar_roleta(offset=0):
    canvas_roleta.delete("all")
    opcoes = list(listbox.get(0, "end"))
    n = len(opcoes)
    if n == 0:
        canvas_roleta.create_text(170,170,text="Adicione nomes à lista!", font=("Arial",13,"bold"), fill="#555")
        return
    ang_setor = 360/n
    centro = (170,170)
    for i, opcao in enumerate(opcoes):
        cor = cores_base[i % len(cores_base)]
        start = i*ang_setor + offset
        canvas_roleta.create_arc(30,30,310,310, start=start, extent=ang_setor, fill=cor, outline="black")
        ang_text = math.radians(start + ang_setor/2)
        x = centro[0] + math.cos(ang_text)*90
        y = centro[1] - math.sin(ang_text)*90
        canvas_roleta.create_text(x,y, text=opcao, font=("Arial",10,"bold"), fill="black", angle=-(start + ang_setor/2 - 90))
    canvas_roleta.create_polygon(165,10,175,10,170,30, fill="black")

def atualizar_roleta():
    desenhar_roleta()

def adicionar():
    nome = entry.get().strip()
    if nome:
        listbox.insert("end", nome)
        entry.delete(0,"end")
        atualizar_roleta()

def remover():
    sel = listbox.curselection()
    if sel:
        listbox.delete(sel)
        atualizar_roleta()

def girar():
    opcoes = list(listbox.get(0,"end"))
    if not opcoes:
        messagebox.showwarning("Aviso","Adicione opções ou gere números para girar!")
        return
    for btn in [botao_girar, botao_adicionar, botao_remover, botao_gerar]:
        btn.config(state="disabled")
    total_giros = random.randint(3,6)*360
    extra = random.randint(0,359)
    destino = total_giros+extra
    vel = 30
    ang = 0
    while vel>0:
        ang += vel
        desenhar_roleta(ang)
        canvas_roleta.update()
        try: winsound.Beep(800+int(vel*10),30)
        except: pass
        time.sleep(0.02)
        if ang<destino and destino-ang<720: vel -=0.5
        elif ang>=destino: break
   
        # Depois do loop de giro:
    ang_setor = 360 / len(opcoes)
    # O ponteiro está no topo (0 graus é à direita no Tkinter), precisamos rotacionar 90 graus para cima
    ang_topo = (360 - (destino % 360) + 90) % 360
    indice_resultado = int(ang_topo // ang_setor) % len(opcoes)
    escolha_final = opcoes[indice_resultado]
    canvas_roleta.create_text(170,330, text=f"🎉 Resultado: {escolha_final} 🎉", font=("Arial",13,"bold"), fill="#333")
    for btn in [botao_girar, botao_adicionar, botao_remover, botao_gerar]:
        btn.config(state="normal")
    
    

def criar_particoes(inicio,fim):
    listbox.delete(0,"end")
    for i in range(inicio,fim+1):
        listbox.insert("end", str(i))
    atualizar_roleta()

def gerar_numeros():
    try:
        inicio = int(entry_inicio.get())
        fim = int(entry_fim.get())
        if inicio>fim:
            messagebox.showwarning("Aviso","Número inicial maior que final. Invertendo.")
            inicio,fim = fim,inicio
        criar_particoes(inicio,fim)
    except ValueError:
        messagebox.showerror("Erro","Digite números válidos!")

# ----------------------------------------------------------------------
# BOTÕES COM IMAGENS ARREDONDADAS
botao_girar = tk.Button(canvas_frame, command=girar, image=img_girar_normal, bd=0, relief='flat', highlightthickness=0)
botao_girar.image_normal = img_girar_normal
botao_girar.image_hover = img_girar_hover
canvas_frame.create_window(260,520, window=botao_girar, anchor="center")

botao_adicionar = tk.Button(canvas_frame, command=adicionar, image=img_adicionar_normal, bd=0, relief='flat', highlightthickness=0)
botao_adicionar.image_normal = img_adicionar_normal
botao_adicionar.image_hover = img_adicionar_hover
canvas_frame.create_window(CENTRO_X_DIREITA-60, Y_BOTOES_NOME, window=botao_adicionar, anchor="n")

botao_remover = tk.Button(canvas_frame, command=remover, image=img_remover_normal, bd=0, relief='flat', highlightthickness=0)
botao_remover.image_normal = img_remover_normal
botao_remover.image_hover = img_remover_hover
canvas_frame.create_window(CENTRO_X_DIREITA+60, Y_BOTOES_NOME, window=botao_remover, anchor="n")

botao_gerar = tk.Button(canvas_frame, command=gerar_numeros, image=img_gerar_normal, bd=0, relief='flat', highlightthickness=0)
botao_gerar.image_normal = img_gerar_normal
botao_gerar.image_hover = img_gerar_hover
canvas_frame.create_window(CENTRO_X_DIREITA+100, Y_BOTAO_NUM, window=botao_gerar, anchor="n")

# Funções hover
def on_enter(event):
    w = event.widget
    if str(w['state'])=='normal':
        w.config(image=w.image_hover)
def on_leave(event):
    w = event.widget
    w.config(image=w.image_normal)
for btn in [botao_girar, botao_adicionar, botao_remover, botao_gerar]:
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# ----------------------------------------------------------------------
# INICIAR
desenhar_roleta()
janela.mainloop()