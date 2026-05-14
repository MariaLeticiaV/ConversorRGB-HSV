import cv2
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

imagem_bgr = None
imagem_hsv = None

img_original_tk = None
img_hsv_tk = None


def abrir_imagem():
    global imagem_bgr, img_original_tk

    caminho = filedialog.askopenfilename(
        filetypes=[("Imagens", "*.jpg *.jpeg *.png *.bmp")]
    )

    if caminho:
        imagem_bgr = cv2.imread(caminho)

        if imagem_bgr is None:
            label_valores.config(text="Erro ao carregar imagem.")
            return

        imagem_rgb = cv2.cvtColor(imagem_bgr, cv2.COLOR_BGR2RGB)
        imagem_rgb = cv2.resize(imagem_rgb, (320, 320))

        img_pil = Image.fromarray(imagem_rgb)
        img_original_tk = ImageTk.PhotoImage(img_pil)

        canvas_original.delete("all")
        canvas_original.create_image(0, 0, anchor="nw", image=img_original_tk)

        canvas_hsv.delete("all")

        label_valores.config(
            text="Imagem carregada com sucesso. Clique em Converter para HSV."
        )


def converter_para_hsv():
    global imagem_bgr, imagem_hsv, img_hsv_tk

    if imagem_bgr is None:
        label_valores.config(text="Selecione uma imagem primeiro.")
        return

    imagem_hsv = cv2.cvtColor(imagem_bgr, cv2.COLOR_BGR2HSV)

    imagem_hsv_visual = cv2.resize(imagem_hsv, (320, 320))

    img_pil = Image.fromarray(imagem_hsv_visual)
    img_hsv_tk = ImageTk.PhotoImage(img_pil)

    canvas_hsv.delete("all")
    canvas_hsv.create_image(0, 0, anchor="nw", image=img_hsv_tk)

    altura, largura, _ = imagem_hsv.shape
    x = largura // 2
    y = altura // 2

    h, s, v = imagem_hsv[y, x]

    label_valores.config(
        text=f"Pixel Central HSV → H: {h} | S: {s} | V: {v}"
    )


janela = tk.Tk()
janela.title("Conversor RGB para HSV")
janela.geometry("900x600")
janela.config(bg="#f0f0f0")

titulo = tk.Label(
    janela,
    text="Projeto de Computação Gráfica\nConversão RGB → HSV",
    font=("Arial", 18, "bold"),
    bg="#f0f0f0"
)
titulo.pack(pady=15)

frame_botoes = tk.Frame(janela, bg="#f0f0f0")
frame_botoes.pack()

btn_abrir = tk.Button(
    frame_botoes,
    text="Abrir Imagem",
    command=abrir_imagem,
    width=20,
    height=2,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 10, "bold")
)
btn_abrir.grid(row=0, column=0, padx=10)

btn_converter = tk.Button(
    frame_botoes,
    text="Converter para HSV",
    command=converter_para_hsv,
    width=20,
    height=2,
    bg="#2196F3",
    fg="white",
    font=("Arial", 10, "bold")
)
btn_converter.grid(row=0, column=1, padx=10)

frame_imagens = tk.Frame(janela, bg="#f0f0f0")
frame_imagens.pack(pady=25)

titulo_original = tk.Label(
    frame_imagens,
    text="Imagem Original",
    font=("Arial", 12, "bold"),
    bg="#f0f0f0"
)
titulo_original.grid(row=0, column=0, padx=30)

titulo_hsv = tk.Label(
    frame_imagens,
    text="Imagem HSV",
    font=("Arial", 12, "bold"),
    bg="#f0f0f0"
)
titulo_hsv.grid(row=0, column=1, padx=30)

canvas_original = tk.Canvas(
    frame_imagens,
    width=320,
    height=320,
    bg="white",
    highlightthickness=1
)
canvas_original.grid(row=1, column=0, padx=30)

canvas_hsv = tk.Canvas(
    frame_imagens,
    width=320,
    height=320,
    bg="white",
    highlightthickness=1
)
canvas_hsv.grid(row=1, column=1, padx=30)

label_valores = tk.Label(
    janela,
    text="Selecione uma imagem.",
    font=("Arial", 13),
    bg="#f0f0f0",
    fg="#333"
)
label_valores.pack(pady=10)

janela.mainloop()