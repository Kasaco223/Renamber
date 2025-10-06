import os
import csv
import re
from pathlib import Path

def verificar_y_reparar():
    """
    Función para verificar y reparar problemas comunes antes de renombrar
    """
    problemas_encontrados = []
    reparaciones_realizadas = []
    
    # Verificar que existe el archivo CSV
    if not os.path.exists("usuarios_orden.csv"):
        problemas_encontrados.append("No se encontró el archivo usuarios_orden.csv")
        return problemas_encontrados, reparaciones_realizadas
    
    # Verificar que existe la carpeta de imágenes originales
    if not os.path.exists("Original_Img"):
        problemas_encontrados.append("No se encontró la carpeta Original_Img")
        return problemas_encontrados, reparaciones_realizadas
    
    # Verificar que hay imágenes en la carpeta
    imagenes = [f for f in os.listdir("Original_Img") 
                if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp'))]
    if not imagenes:
        problemas_encontrados.append("No se encontraron imágenes en la carpeta Original_Img")
        return problemas_encontrados, reparaciones_realizadas
    
    # Verificar que el CSV tiene contenido válido
    try:
        with open("usuarios_orden.csv", 'r', encoding='utf-8') as file:
            contenido = file.read().strip()
            nombres = [nombre.strip() for nombre in contenido.split(',') if nombre.strip()]
        
        if not nombres:
            problemas_encontrados.append("El archivo CSV está vacío o no tiene nombres válidos")
            return problemas_encontrados, reparaciones_realizadas
        
        # Verificar nombres duplicados en el CSV (solo advertencia, no error)
        nombres_duplicados = [nombre for nombre in set(nombres) if nombres.count(nombre) > 1]
        if nombres_duplicados:
            print(f"⚠️  Advertencia: Nombres duplicados encontrados: {', '.join(nombres_duplicados)}")
            print(f"   Se agregarán números automáticamente a los duplicados")
        
        # Verificar que los nombres no estén vacíos
        nombres_vacios = [i for i, nombre in enumerate(nombres) if not nombre.strip()]
        if nombres_vacios:
            problemas_encontrados.append(f"Posiciones con nombres vacíos: {nombres_vacios}")
        
    except Exception as e:
        problemas_encontrados.append(f"Error al leer el archivo CSV: {e}")
        return problemas_encontrados, reparaciones_realizadas
    
    # Verificar que las imágenes tienen el formato esperado
    imagenes_sin_numero = []
    for imagen in imagenes:
        if not re.search(r'[-\s]?(\d+)\.', imagen):
            imagenes_sin_numero.append(imagen)
    
    if imagenes_sin_numero:
        problemas_encontrados.append(f"Imágenes sin número en el nombre: {', '.join(imagenes_sin_numero)}")
    
    return problemas_encontrados, reparaciones_realizadas

def procesar_nombres_duplicados(nombres):
    """
    Función para procesar nombres duplicados agregando números
    """
    nombres_procesados = []
    contadores = {}
    
    for nombre in nombres:
        if nombre in contadores:
            contadores[nombre] += 1
            nombre_final = f"{nombre} {contadores[nombre]}"
        else:
            contadores[nombre] = 0
            nombre_final = nombre
        
        nombres_procesados.append(nombre_final)
    
    return nombres_procesados

def determinar_offset_numeracion(imagenes):
    """
    Función para determinar si hay que restar 1 al número de la imagen
    basándose en el primer número encontrado
    """
    numeros_encontrados = []
    
    for imagen in imagenes:
        match = re.search(r'[-\s]?(\d+)\.', imagen)
        if match:
            numero = int(match.group(1))
            numeros_encontrados.append(numero)
    
    if not numeros_encontrados:
        return 0  # Por defecto, no restar
    
    # Si el primer número es 0, no restar nada
    # Si el primer número es 1, restar 1
    primer_numero = min(numeros_encontrados)
    
    if primer_numero == 0:
        return 0  # No restar nada
    elif primer_numero == 1:
        return 1  # Restar 1
    else:
        # Para otros casos, asumir que no hay que restar
        return 0

def renombrar_imagenes():
    """
    Script para renombrar imágenes basándose en el número extraído del nombre
    y los nombres del archivo CSV usuarios_orden.csv
    """
    
    print("🔍 Verificando archivos y carpetas...")
    problemas, reparaciones = verificar_y_reparar()
    
    if problemas:
        print("\n⚠️  PROBLEMAS ENCONTRADOS:")
        for problema in problemas:
            print(f"   • {problema}")
        print("\n❌ No se puede continuar. Por favor, corrija los problemas antes de ejecutar el script.")
        return
    
    if reparaciones:
        print("\n🔧 REPARACIONES REALIZADAS:")
        for reparacion in reparaciones:
            print(f"   • {reparacion}")
    
    # Rutas de archivos y carpetas
    csv_file = "usuarios_orden.csv"
    original_folder = "Original_Img"
    output_folder = "Renombradas_Img"
    
    # Crear carpeta de salida si no existe
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"📁 Carpeta '{output_folder}' creada")
    
    # Leer nombres del archivo CSV
    nombres = []
    try:
        with open(csv_file, 'r', encoding='utf-8') as file:
            # Leer la primera línea y dividir por comas
            contenido = file.read().strip()
            nombres = [nombre.strip() for nombre in contenido.split(',') if nombre.strip()]
        
        # Procesar nombres duplicados
        nombres_procesados = procesar_nombres_duplicados(nombres)
        
        print(f"📋 Se leyeron {len(nombres)} nombres del archivo CSV")
        print(f"📋 Después de procesar duplicados: {len(nombres_procesados)} nombres")
        
        # Mostrar los cambios si hay duplicados
        if nombres != nombres_procesados:
            print(f"\n🔧 Nombres procesados para evitar duplicados:")
            for i, (original, procesado) in enumerate(zip(nombres, nombres_procesados)):
                if original != procesado:
                    print(f"   {i:2d}: '{original}' → '{procesado}'")
        
    except FileNotFoundError:
        print(f"❌ Error: No se encontró el archivo {csv_file}")
        return
    except Exception as e:
        print(f"❌ Error al leer el archivo CSV: {e}")
        return
    
    # Verificar que existe la carpeta de imágenes originales
    if not os.path.exists(original_folder):
        print(f"❌ Error: No se encontró la carpeta {original_folder}")
        return
    
    # Obtener todas las imágenes de la carpeta original
    imagenes = []
    for archivo in os.listdir(original_folder):
        if archivo.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
            imagenes.append(archivo)
    
    print(f"🖼️  Se encontraron {len(imagenes)} imágenes en {original_folder}")
    
    # Determinar el offset de numeración
    offset = determinar_offset_numeracion(imagenes)
    print(f"🔢 Offset de numeración detectado: {offset} (primer número de imagen: {min([int(re.search(r'[-\s]?(\d+)\.', img).group(1)) for img in imagenes if re.search(r'[-\s]?(\d+)\.', img)])})")
    
    # Verificar si hay más nombres que imágenes o viceversa
    if len(nombres_procesados) > len(imagenes):
        print(f"⚠️  Advertencia: Hay más nombres ({len(nombres_procesados)}) que imágenes ({len(imagenes)})")
        print(f"   Los nombres sobrantes no se usarán")
    elif len(imagenes) > len(nombres_procesados):
        print(f"⚠️  Advertencia: Hay más imágenes ({len(imagenes)}) que nombres ({len(nombres_procesados)})")
        print(f"   Algunas imágenes no podrán ser renombradas")
    
    # Contadores para estadísticas
    procesadas = 0
    errores = 0
    fuera_rango = 0
    
    print(f"\n🔄 Iniciando proceso de renombrado...")
    
    # Procesar cada imagen
    for imagen in imagenes:
        # Extraer el número del nombre de la imagen usando regex
        # Busca patrones como "Pilatos_QRAcceso-1.png", "Pilatos_QRAcceso 1.png", "Pilatos_QRAcceso1.png", "Pilatos_QRAcceso01.png" y extrae el "1"
        match = re.search(r'[-\s]?(\d+)\.', imagen)
        
        if match:
            numero_imagen = int(match.group(1))  # Convierte "01" a 1, "02" a 2, etc.
            numero_csv = numero_imagen - offset  # Aplica el offset detectado
            
            # Verificar que el número está dentro del rango de nombres disponibles
            if 0 <= numero_csv < len(nombres_procesados):
                nombre_nuevo = nombres_procesados[numero_csv]  # El número de la imagen corresponde al índice del CSV
                
                # Obtener la extensión del archivo original
                extension = os.path.splitext(imagen)[1]
                
                # Crear el nuevo nombre de archivo
                nuevo_nombre = f"{nombre_nuevo}{extension}"
                ruta_destino = os.path.join(output_folder, nuevo_nombre)

                # Si el archivo ya existe, agregar un número incremental
                contador = 1
                while os.path.exists(ruta_destino):
                    nuevo_nombre = f"{nombre_nuevo} {contador}{extension}"
                    ruta_destino = os.path.join(output_folder, nuevo_nombre)
                    contador += 1
                
                # Ruta completa de origen y destino
                ruta_origen = os.path.join(original_folder, imagen)
                
                try:
                    # Copiar y renombrar el archivo
                    import shutil
                    shutil.copy2(ruta_origen, ruta_destino)
                    print(f"✓ {imagen} → {nuevo_nombre} (imagen #{numero_imagen} → CSV índice {numero_csv})")
                    procesadas += 1
                except Exception as e:
                    print(f"❌ Error al procesar {imagen}: {e}")
                    errores += 1
            else:
                print(f"⚠️  El número {numero_imagen} (índice CSV {numero_csv}) está fuera del rango (0-{len(nombres_procesados)-1}) para {imagen}")
                fuera_rango += 1
        else:
            print(f"⚠️  No se pudo extraer el número del nombre {imagen}")
            errores += 1
    
    # Mostrar resumen final
    print(f"\n{'='*50}")
    print(f"📊 RESUMEN DEL PROCESO:")
    print(f"✓ Imágenes procesadas exitosamente: {procesadas}")
    if fuera_rango > 0:
        print(f"⚠️  Imágenes fuera de rango: {fuera_rango}")
    if errores > 0:
        print(f"❌ Errores encontrados: {errores}")
    print(f"📁 Las imágenes renombradas se encuentran en: '{output_folder}'")
    print(f"{'='*50}")

if __name__ == "__main__":
    renombrar_imagenes() 