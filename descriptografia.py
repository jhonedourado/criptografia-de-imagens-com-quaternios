import numpy as np
from PIL import Image
from operacoes import conjugado, rotacao

def descriptografia(img_criptografada, q_chave):
    altura, largura, num_canais = img_criptografada.shape

    img_descriptografada = np.zeros_like(img_criptografada, dtype=np.float64)

    q_chave = conjugado(q_chave)

    pixel_anterior = [0.0, 0.0, 0.0]
    for i in range(altura):
        for j in range(largura):
            q_pixel = [
                0.0,
                float(img_criptografada[i, j][0]),
                float(img_criptografada[i, j][1]),
                float(img_criptografada[i, j][2])
            ]

            pixel_revertido = rotacao(q_chave, q_pixel)

            img_descriptografada[i, j] = np.round([
                pixel_revertido[1],
                pixel_revertido[2],
                pixel_revertido[3]
            ])

            pixel_anterior = [q_pixel[1], q_pixel[2], q_pixel[3]]

    pixel_anterior = [0.0, 0.0, 0.0]
    for i in range(altura - 1, -1, -1):
        for j in range(largura - 1, -1, -1):

            pixel_difuso = [
                (img_descriptografada[i, j][0] - pixel_anterior[0]) % 256,
                (img_descriptografada[i, j][1] - pixel_anterior[1]) % 256,
                (img_descriptografada[i, j][2] - pixel_anterior[2]) % 256
            ]

            pixel_anterior = [img_descriptografada[i, j][0], img_descriptografada[i, j][1], img_descriptografada[i, j][2]]
    
            img_descriptografada[i, j] = [
                pixel_difuso[0],
                pixel_difuso[1],
                pixel_difuso[2]
            ]

    pixel_anterior = [0.0, 0.0, 0.0]
    for i in range(altura):
        for j in range(largura):
            pixel_original = [
                (img_descriptografada[i, j][0] - pixel_anterior[0]) % 256,
                (img_descriptografada[i, j][1] - pixel_anterior[1]) % 256,
                (img_descriptografada[i, j][2] - pixel_anterior[2]) % 256
            ]

            pixel_anterior = [img_descriptografada[i, j][0], img_descriptografada[i, j][1], img_descriptografada[i, j][2]]
            
            img_descriptografada[i, j] = [
                pixel_original[0],
                pixel_original[1],
                pixel_original[2]
            ]

    return img_descriptografada
