import os
import csv
import shutil
import unicodedata
import re

def normalizar_texto(texto):
    """
    Normaliza el texto removiendo acentos, convirtiendo a minúsculas y eliminando espacios
    para hacer comparaciones insensibles a tildes, mayúsculas y espacios
    """
    # Remover acentos
    texto_sin_acentos = unicodedata.normalize('NFD', texto)
    texto_sin_acentos = ''.join(c for c in texto_sin_acentos if not unicodedata.combining(c))
    # Convertir a minúsculas y eliminar espacios
    return texto_sin_acentos.lower().replace(' ', '').strip()

def organizar_por_faccion():
    """
    Script para organizar las imágenes renombradas por facción
    según el archivo usuarios.csv
    """
    
    # Rutas de archivos y carpetas
    usuarios_csv = "usuarios.csv"
    imagenes_folder = "Renombradas_Img"
    facciones_folder = "facciones"
    
    # Crear carpeta de facciones si no existe
    if not os.path.exists(facciones_folder):
        os.makedirs(facciones_folder)
    
    # Leer el archivo usuarios.csv
    usuarios_data = {}
    try:
        with open(usuarios_csv, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                nombre = row['Nombre'].strip()
                faccion = row['Facción'].strip()
                # Normalizar el nombre para búsquedas
                nombre_normalizado = normalizar_texto(nombre)
                usuarios_data[nombre_normalizado] = {
                    'nombre_original': nombre,
                    'faccion': faccion
                }
        print(f"Se leyeron {len(usuarios_data)} usuarios del archivo CSV")
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {usuarios_csv}")
        return
    except Exception as e:
        print(f"Error al leer el archivo CSV: {e}")
        return
    
    # Verificar que existe la carpeta de imágenes renombradas
    if not os.path.exists(imagenes_folder):
        print(f"Error: No se encontró la carpeta {imagenes_folder}")
        return
    
    # Obtener todas las imágenes renombradas
    imagenes = []
    for archivo in os.listdir(imagenes_folder):
        if archivo.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
            imagenes.append(archivo)
    
    print(f"Se encontraron {len(imagenes)} imágenes en {imagenes_folder}")
    
    # Contadores para estadísticas
    procesadas = 0
    no_encontradas = 0
    
    # Procesar cada imagen
    for imagen in imagenes:
        # Obtener el nombre sin extensión
        nombre_imagen = os.path.splitext(imagen)[0]
        # Eliminar número incremental al final (por ejemplo, 'Angela Arboleda 1' -> 'Angela Arboleda')
        nombre_base = re.sub(r' \d+$', '', nombre_imagen)
        nombre_normalizado = normalizar_texto(nombre_base)
        nombre_completo_normalizado = normalizar_texto(nombre_imagen)
        
        # Debug: mostrar algunos ejemplos
        if len(imagenes) <= 5 or imagen in ["Fernando salazar 1.png", "Fernando salazar 2.png", "JuanDuque 2.png"]:
            print(f"\nDEBUG - Imagen: {imagen}")
            print(f"  Nombre base: '{nombre_base}'")
            print(f"  Nombre normalizado: '{nombre_normalizado}'")
            print(f"  Nombre completo normalizado: '{nombre_completo_normalizado}'")
            print(f"  ¿Está en usuarios_data? Base: {nombre_normalizado in usuarios_data}, Completo: {nombre_completo_normalizado in usuarios_data}")
            if nombre_normalizado in usuarios_data:
                print(f"  ✓ Encontrado por nombre base")
            elif nombre_completo_normalizado in usuarios_data:
                print(f"  ✓ Encontrado por nombre completo")
            else:
                print(f"  ✗ No encontrado")
                # Mostrar algunos nombres del CSV para comparar
                print(f"  Ejemplos del CSV: {list(usuarios_data.keys())[:3]}")
        
        # Buscar el usuario en el CSV (tanto el nombre base como el nombre completo)
        if nombre_normalizado in usuarios_data:
            usuario_info = usuarios_data[nombre_normalizado]
            faccion = usuario_info['faccion']
            nombre_original = usuario_info['nombre_original']
            print(f"  DEBUG: Encontrado por nombre base - Facción: {faccion}")
        elif nombre_completo_normalizado in usuarios_data:
            usuario_info = usuarios_data[nombre_completo_normalizado]
            faccion = usuario_info['faccion']
            nombre_original = usuario_info['nombre_original']
            print(f"  DEBUG: Encontrado por nombre completo - Facción: {faccion}")
        else:
            print(f"⚠️ No se encontró información para: {nombre_imagen}")
            no_encontradas += 1
            continue
        
        # Crear carpeta de facción si no existe
        faccion_folder = os.path.join(facciones_folder, faccion)
        if not os.path.exists(faccion_folder):
            os.makedirs(faccion_folder)
            print(f"  DEBUG: Carpeta creada: {faccion_folder}")
        
        # Ruta de origen y destino
        ruta_origen = os.path.join(imagenes_folder, imagen)
        ruta_destino = os.path.join(faccion_folder, imagen)
        
        print(f"  DEBUG: Origen: {ruta_origen}")
        print(f"  DEBUG: Destino: {ruta_destino}")
        print(f"  DEBUG: ¿Existe origen? {os.path.exists(ruta_origen)}")
        print(f"  DEBUG: ¿Existe destino? {os.path.exists(ruta_destino)}")
        
        # Verificar si el archivo de destino ya existe
        if os.path.exists(ruta_destino):
            print(f"Advertencia: El archivo {imagen} ya existe en {faccion}, se omitirá")
            continue
        
        try:
            # Mover el archivo a la carpeta de facción
            shutil.move(ruta_origen, ruta_destino)
            print(f"✓ {imagen} → {faccion}/{imagen}")
            procesadas += 1
            print(f"  DEBUG: Archivo movido exitosamente. Procesadas: {procesadas}")
        except Exception as e:
            print(f"Error al mover {imagen}: {e}")
            print(f"  DEBUG: Error completo: {str(e)}")
    
    # Mostrar estadísticas finales
    print(f"\n=== ESTADÍSTICAS ===")
    print(f"Imágenes procesadas: {procesadas}")
    print(f"Imágenes no encontradas: {no_encontradas}")
    print(f"Total de imágenes: {len(imagenes)}")
    
    # Verificar si quedaron imágenes en la carpeta original
    imagenes_restantes = [f for f in os.listdir(imagenes_folder) 
                         if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp'))]
    
    if imagenes_restantes:
        print(f"\n⚠️ Quedaron {len(imagenes_restantes)} imágenes sin procesar en {imagenes_folder}")
        for img in imagenes_restantes:
            print(f"  - {img}")
    else:
        print(f"\n✅ Todas las imágenes fueron procesadas. La carpeta {imagenes_folder} quedó vacía.")
    
    # Mostrar estadísticas por facción
    print(f"\n=== IMÁGENES POR FACCIÓN ===")
    if os.path.exists(facciones_folder):
        for faccion in os.listdir(facciones_folder):
            faccion_path = os.path.join(facciones_folder, faccion)
            if os.path.isdir(faccion_path):
                imagenes_faccion = [f for f in os.listdir(faccion_path) 
                                  if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp'))]
                print(f"{faccion}: {len(imagenes_faccion)} imágenes")

if __name__ == "__main__":
    organizar_por_faccion() 