from PIL import Image
import cv2
import numpy as np
from filtros import espejo, ecualizar, suavizar_rostro
 
class EditorImagen:
    def __init__(self, ruta, clip_limit=1.5, d_bilateral=9):
        self.ruta = ruta
        self.imagen_cv = cv2.imread(ruta)
        nombre = f"imagen_original.jpg"
        cv2.imwrite(nombre, self.imagen_cv)
        self.clip_limit = clip_limit
        self.d_bilateral = d_bilateral          
 
    def aplicar_ecualizacion(self):
        # ECUALIZACION (BRILLO Y CONTRASTE)
        self.imagen_cv = ecualizar(self.imagen_cv)
        #IMAGEN INTERMEDIA
        nombre = f"imagen_brillo_y_contraste.jpg"
        cv2.imwrite(nombre, self.imagen_cv)
 
    def aplicar_suavizado(self):
        #SUAVIZA ROSTRO
        self.imagen_cv = suavizar_rostro(self.imagen_cv)
        #IMAGEN INTERMEDIA
        nombre = f"imagen_rostro_suavizado.jpg"
        cv2.imwrite(nombre, self.imagen_cv)

    def aplicar_espejo(self):
        #ESPEJA IMAGEN
        self.imagen_cv = espejo(self.imagen_cv)
        #IMAGEN INTERMEDIA
        nombre = f"foto_espejada.jpg"
        cv2.imwrite(nombre, self.imagen_cv)
 
    def guardar_final(self):
        nombre = f"imagen_final.jpg"
        cv2.imwrite(nombre, self.imagen_cv)