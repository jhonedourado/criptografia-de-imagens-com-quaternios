import numpy as np
from PIL import Image
from chave import gerar_quaternio, gerar_chave, alterar_chave
from criptografia import criptografia
from descriptografia import descriptografia
from psnr import calc_psnr
from alteracao_pixel import alterar_pixel
from npcr_uaci import calc_npcr, calc_uaci
from histograma import plotar_histograma
from teste_qui_quadrado import calc_qui_quadrado

nome_img = "foto-ufrb"
caminho_img = f"{nome_img}.jpg"

quaternio = gerar_quaternio()
chave = gerar_chave(quaternio)

img_criptografada = criptografia(caminho_img, chave)

c_min, c_max = img_criptografada.min(), img_criptografada.max()
img_visual = ((img_criptografada - c_min) / (c_max - c_min) * 255).astype(np.uint8)
Image.fromarray(img_visual).save(f"{nome_img}-criptografada.png")

img_descriptografada = descriptografia(img_criptografada, chave)

Image.fromarray(img_descriptografada.astype(np.uint8)).save(f"{nome_img}-descriptografada.png")

psnr = calc_psnr(caminho_img, f"{nome_img}-descriptografada.png")

img_alterada = alterar_pixel(nome_img, caminho_img)
img_alterada_criptografada = criptografia(img_alterada, chave)

c_min, c_max = img_alterada_criptografada.min(), img_alterada_criptografada.max()
img_visual = ((img_alterada_criptografada - c_min) / (c_max - c_min) * 255).astype(np.uint8)
Image.fromarray(img_visual).save(f"{nome_img}-alterada-criptografada.png")

npcr = calc_npcr(img_criptografada, img_alterada_criptografada)
uaci = calc_uaci(img_criptografada, img_alterada_criptografada)

chave_alterada = alterar_chave(quaternio)
img_descriptografada_chave_alterada = descriptografia(img_criptografada, chave_alterada)

Image.fromarray(img_descriptografada_chave_alterada.astype(np.uint8)).save(f"{nome_img}-descriptografada-com-chave-alterada.png")

psnr_alterada = calc_psnr(caminho_img, f"{nome_img}-descriptografada-com-chave-alterada.png")
npcr_alterada = calc_npcr(img_descriptografada, img_descriptografada_chave_alterada)
uaci_alterada = calc_uaci(img_descriptografada, img_descriptografada_chave_alterada)

valores_chi2_original, valores_chi2_criptografada = calc_qui_quadrado(caminho_img, f"{nome_img}-criptografada.png")

print(f"""
\n
Quatérnio: {quaternio}\n
Chave: {chave}\n
PSNR: {psnr}\n
NPCR: {npcr}\n
UACI: {uaci}\n
Chave alterada: {chave_alterada}\n
PSNR Img Alterada: {psnr_alterada}\n
NPCR Img Alterada: {npcr_alterada}\n
UACI Img Alterada: {uaci_alterada}\n
\n
Chi2 Img Original (BGR):\n
{valores_chi2_original}\n
\n
Chi2 Img Criptografada (BGR):\n
{valores_chi2_criptografada}\n
\n
""")

plotar_histograma(caminho_img, f"{nome_img}-criptografada.png")
