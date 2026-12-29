import cv2

def calc_psnr(caminho_img_original, caminho_img_descriptografada):
    img_original = cv2.imread(caminho_img_original)
    img_descriptografada = cv2.imread(caminho_img_descriptografada)

    psnr = cv2.PSNR(img_original, img_descriptografada)

    return psnr
