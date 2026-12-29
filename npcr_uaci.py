import numpy as np
from PIL import Image
from criptografia import criptografia

def calc_npcr(img_criptografada_1, img_criptografada_2):
    diferencas = img_criptografada_1 != img_criptografada_2

    npcr = (np.sum(diferencas) / diferencas.size) * 100

    return npcr

def calc_uaci(img_criptografada_1, img_criptografada_2):
    arr1 = np.asarray(img_criptografada_1, dtype=np.float64)
    arr2 = np.asarray(img_criptografada_2, dtype=np.float64)

    diferenca_absoluta = np.abs(arr1 - arr2)
    L = max(img_criptografada_1.max(), img_criptografada_2.max()) - min(img_criptografada_1.min(), img_criptografada_2.min())

    uaci = (np.sum(diferenca_absoluta) / (arr1.size * L)) * 100

    return uaci
