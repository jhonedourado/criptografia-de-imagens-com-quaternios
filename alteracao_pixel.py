from PIL import Image

def alterar_pixel(nome_img, caminho_img):
    img = Image.open(caminho_img)

    pixel_atual = img.getpixel((0, 0))

    novo_pixel = list(pixel_atual)
    if novo_pixel[0] == 255:
        novo_pixel[0] -= 1
    else:
        novo_pixel[0] += 1
    
    novo_pixel = tuple(novo_pixel)
    img.putpixel((0, 0), novo_pixel)

    caminho_img_alterada = f"{nome_img}-alterada.png"
    img.save(caminho_img_alterada)

    return caminho_img_alterada
