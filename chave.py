import random
import math

def gerar_quaternio(min=-1, max=1):
    w = random.uniform(min, max)
    x = random.uniform(min, max)
    y = random.uniform(min, max)
    z = random.uniform(min, max)
    
    return [w, x, y, z]

def gerar_chave(quaternio):
    w, x, y, z = quaternio

    norma = math.sqrt(w**2 + x**2 + y**2 + z**2)

    chave = [w / norma, x / norma, y / norma, z / norma]
  
    return chave

def alterar_chave(quaternio):
    w, x, y, z = quaternio

    quaternio_alterado = [w, x, y, z+0.1]

    chave_alterada = gerar_chave(quaternio_alterado)

    return chave_alterada
