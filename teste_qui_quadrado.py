import cv2
import numpy as np

cores = ["blue", "green", "red"]

def calc_qui_quadrado(caminho_img_original, caminho_img_criptografada):
    img_original = cv2.imread(caminho_img_original)
    img_criptografada = cv2.imread(caminho_img_criptografada)

    # frequência média esperada p_barra = (M * N) / 256
    altura, largura = img_original.shape[:2]
    total_pixels = altura * largura
    p_barra = total_pixels / 256.0

    valores_chi2_original = [] # no padrão BGR
    valores_chi2_criptografada = [] # no padrão BGR
    for canal_cor in range(3):
        # frequência observada p_i para cada nível de 0 a 255
        p_i_original = cv2.calcHist([img_original], [canal_cor], None, [256], [0, 256]).ravel()
        p_i_criptografada = cv2.calcHist([img_criptografada], [canal_cor], None, [256], [0, 256]).ravel()

        # soma de (p_i - p_barra)^2 / p_barra
        chi2_original = np.sum(((p_i_original - p_barra) ** 2) / p_barra)
        chi2_criptografada = np.sum(((p_i_criptografada - p_barra) ** 2) / p_barra)

        valores_chi2_original.append(float(chi2_original))
        valores_chi2_criptografada.append(float(chi2_criptografada))
  
    return valores_chi2_original, valores_chi2_criptografada
