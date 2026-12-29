import numpy as np
from PIL import Image
from operacoes import rotacao

def criptografia(caminho_img, q_chave):
    img = Image.open(caminho_img)
    img_np = np.array(img)
    altura, largura, num_canais = img_np.shape

    img_criptografada = np.zeros_like(img_np, dtype=np.float64)

    # primeira camada de difusão
    pixel_anterior = [0.0, 0.0, 0.0]
    for i in range(altura):
        for j in range(largura):
            pixel_difuso_1 = [
                (float(img_np[i, j][0]) + pixel_anterior[0]) % 256,
                (float(img_np[i, j][1]) + pixel_anterior[1]) % 256,
                (float(img_np[i, j][2]) + pixel_anterior[2]) % 256
            ]

            img_criptografada[i, j] = [
                pixel_difuso_1[0],
                pixel_difuso_1[1],
                pixel_difuso_1[2]
            ]

            pixel_anterior = img_criptografada[i, j]

    # segunda camada de difusão
    pixel_anterior = [0.0, 0.0, 0.0]
    for i in range(altura - 1, -1, -1):
        for j in range(largura - 1, -1, -1):
            pixel_difuso_2 = [
                (img_criptografada[i, j][0] + pixel_anterior[0]) % 256,
                (img_criptografada[i, j][1] + pixel_anterior[1]) % 256,
                (img_criptografada[i, j][2] + pixel_anterior[2]) % 256
            ]

            img_criptografada[i, j] = [
                pixel_difuso_2[0],
                pixel_difuso_2[1],
                pixel_difuso_2[2]
            ]

            pixel_anterior = img_criptografada[i, j]

    pixel_anterior = [0.0, 0.0, 0.0]
    for i in range(altura):
        for j in range(largura):
            q_pixel = [
                0.0,
                img_criptografada[i, j][0],
                img_criptografada[i, j][1],
                img_criptografada[i, j][2]
            ]

            pixel_rotacionado = rotacao(q_chave, q_pixel)

            img_criptografada[i, j] = [
                pixel_rotacionado[1],
                pixel_rotacionado[2],
                pixel_rotacionado[3]
            ]

            pixel_anterior = img_criptografada[i, j]

    return img_criptografada
