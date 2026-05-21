from PIL import Image, ImageOps
import cv2
import numpy as np
 
# FUNCIONES PILLOW
def espejo(imagen_cv):
    # OpenCV a Pillow
    imagen_pil = Image.fromarray(cv2.cvtColor(imagen_cv, cv2.COLOR_BGR2RGB))
    # Espejo con Pillow
    imagen_pil = imagen_pil.transpose(Image.FLIP_LEFT_RIGHT)
    # Pillow a OpenCV 
    return cv2.cvtColor(np.array(imagen_pil), cv2.COLOR_RGB2BGR)
 
# FUNCIONES OPEN CV
def ecualizar(imagen_cv, clip_limit=1.5):
    #Mejora el brillo/contraste automáticamente 
    ycrcb = cv2.cvtColor(imagen_cv, cv2.COLOR_BGR2YCrCb)
    clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=(8, 8))
    ycrcb[:, :, 0] = clahe.apply(ycrcb[:, :, 0])
    return cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)
 
def suavizar_rostro(imagen_cv, d=9):
    #Suaviza el rostro 
    return cv2.bilateralFilter(imagen_cv, d=d, sigmaColor=50, sigmaSpace=50)