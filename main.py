import argparse
from editor import EditorImagen
 
parser = argparse.ArgumentParser(
    description="Editor de selfies: ecualización, suavizado de rostro y espejo."
)
 
parser.add_argument(
    "ruta",
    nargs="?",                  
    default=None,
    help="Ruta de la imagen a procesar (ej: foto.jpg)"
)
 
parser.add_argument(
    "--clip",
    type=float,
    default=1.5,
    help="Intensidad de la ecualización CLAHE, entre 0.5 y 3.0. (default: 1.5)"
)
 
parser.add_argument(
    "--suavizado",
    type=int,
    default=9,
    help="Intensidad del suavizado bilateral, valores recomendados entre 5 y 15. (default: 9)"
)

parser.add_argument(
    "--espejo",
    type=bool,
    default=True,
    help="Espejado de imagen. (Default: True)"
)
 
args = parser.parse_args()

# USUARIO SUBE IMAGEN
if args.ruta is None:
    args.ruta = input("Ingresar la ruta de la imagen: ")
 
# Edicion
editor = EditorImagen(args.ruta, clip_limit=args.clip, d_bilateral=args.suavizado)
 
editor.aplicar_ecualizacion()
editor.aplicar_suavizado()
if args.espejo:
    editor.aplicar_espejo()
editor.guardar_final()