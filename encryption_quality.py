import cv2
import numpy as np

def eq_canal(canal_original: np.ndarray, canal_criptografado: np.ndarray) -> float:
    o_p = cv2.calcHist([canal_original], [0], None, [256], [0, 256]).ravel()
    o_c = cv2.calcHist([canal_criptografado], [0], None, [256], [0, 256]).ravel()
    return float(np.sum(np.abs(o_p - o_c)) / 256.0)

def eq_rgb(img_original: np.ndarray, img_criptografada: np.ndarray) -> dict:
    # OpenCV lê no formato BGR
    eq_r = eq_canal(img_original[:, :, 2], img_criptografada[:, :, 2])
    eq_g = eq_canal(img_original[:, :, 1], img_criptografada[:, :, 1])
    eq_b = eq_canal(img_original[:, :, 0], img_criptografada[:, :, 0])

    return {
        "R": eq_r,
        "G": eq_g,
        "B": eq_b,
        "media_RGB": float(np.mean([eq_r, eq_g, eq_b])),
    }

def eq_max_canal(altura: int, largura: int) -> float:
    return float((510 * altura * largura) / (256**2))

img_orig = cv2.imread("foto-ufrb.jpg")
img_cifr = cv2.imread("foto-ufrb-criptografada.png")

resultados = eq_rgb(img_orig, img_cifr)
altura, largura = img_orig.shape[:2]
eq_max = eq_max_canal(altura, largura)

print(f"EQ - Canal R: {resultados['R']:.2f}")
print(f"EQ - Canal G: {resultados['G']:.2f}")
print(f"EQ - Canal B: {resultados['B']:.2f}")
print(f"EQ - Média RGB: {resultados['media_RGB']:.2f}")
print(f"EQ_max teórico por canal ({altura}x{largura}): {eq_max:.2f}")
