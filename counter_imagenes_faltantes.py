import os
import re

# Leer nombres del archivo usuarios_orden.csv
csv_file = 'usuarios_orden.csv'
with open(csv_file, 'r', encoding='utf-8') as f:
    contenido = f.read().strip()
    nombres_csv = [nombre.strip() for nombre in contenido.split(',')]

# Normalizar nombres (sin acentos, minúsculas, sin espacios)
def normalizar(texto):
    import unicodedata
    texto = unicodedata.normalize('NFD', texto)
    texto = ''.join(c for c in texto if not unicodedata.combining(c))
    return texto.lower().replace(' ', '').strip()

nombres_csv_normalizados = set(normalizar(re.sub(r' \d+$', '', n)) for n in nombres_csv)

# Recorrer todas las imágenes en subcarpetas de 'facciones/' y recolectar nombres base
imagenes_en_facciones = set()
for faccion in os.listdir('facciones'):
    faccion_path = os.path.join('facciones', faccion)
    if os.path.isdir(faccion_path):
        for archivo in os.listdir(faccion_path):
            if archivo.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
                nombre_base = os.path.splitext(archivo)[0]
                nombre_base = re.sub(r' \d+$', '', nombre_base)
                nombre_base = normalizar(nombre_base)
                imagenes_en_facciones.add(nombre_base)

# Buscar nombres que están en el CSV pero no en las imágenes
faltantes = [nombres_csv[i] for i, n in enumerate(nombres_csv)
             if normalizar(re.sub(r' \d+$', '', n)) not in imagenes_en_facciones]

print(f"Total en CSV: {len(nombres_csv)}")
print(f"Total imágenes encontradas: {len(imagenes_en_facciones)}")
print(f"Faltantes: {len(faltantes)}")
if faltantes:
    print("Nombres sin imagen:")
    for nombre in faltantes:
        print(f"- {nombre}")
else:
    print("¡No faltan imágenes!") 