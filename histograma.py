import cv2
import matplotlib.pyplot as plt

cores = ["blue", "green", "red"]

def plotar_histograma(caminho_img_original, caminho_img_criptografada):
    img_original = cv2.imread(caminho_img_original)
    img_criptografada = cv2.imread(caminho_img_criptografada)

    for canal_cor in range(3):
        hist_original = cv2.calcHist([img_original], [canal_cor], None, [256], [0, 256]).ravel()
        hist_criptografado = cv2.calcHist([img_criptografada], [canal_cor], None, [256], [0, 256]).ravel()

        # plota os dois histogramas para comparação visual
        fig, axes = plt.subplots(2, 1, figsize=(8, 6), sharex=True)

        # imagem original
        axes[0].bar(range(256), hist_original, width=1.0, color=cores[canal_cor])
        axes[0].set_xlabel("Nível de intensidade do pixel (0–255)")
        axes[0].set_ylabel("Frequência (contagem)")

        # imagem criptografada
        axes[1].bar(range(256), hist_criptografado, width=1.0, color=cores[canal_cor])
        axes[1].set_xlabel("Nível de intensidade do pixel (0–255)")
        axes[1].set_ylabel("Frequência (contagem)")

        plt.tight_layout()
        plt.show()
