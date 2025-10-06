import os
import re

def diagnosticar_correspondencia():
    """
    Script para diagnosticar la correspondencia entre números de imagen y nombres del CSV
    """
    
    # Leer nombres del CSV
    with open("usuarios_orden.csv", 'r', encoding='utf-8') as file:
        contenido = file.read().strip()
        nombres = [nombre.strip() for nombre in contenido.split(',') if nombre.strip()]
    
    print(f"📋 Nombres en el CSV ({len(nombres)}):")
    for i, nombre in enumerate(nombres):
        print(f"   {i:2d}: {nombre}")
    
    print(f"\n🖼️  Imágenes encontradas:")
    
    # Obtener imágenes ordenadas por número
    imagenes = []
    for archivo in os.listdir("Original_Img"):
        if archivo.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
            match = re.search(r'[-\s]?(\d+)\.', archivo)
            if match:
                numero = int(match.group(1))
                imagenes.append((numero, archivo))
    
    # Ordenar por número
    imagenes.sort(key=lambda x: x[0])
    
    print(f"   Total de imágenes: {len(imagenes)}")
    print(f"   Rango de números: {imagenes[0][0]} - {imagenes[-1][0]}")
    
    print(f"\n📊 CORRESPONDENCIA:")
    print(f"{'Número':<6} {'Imagen':<25} {'Nombre CSV':<25} {'Estado'}")
    print("-" * 70)
    
    for numero, imagen in imagenes:
        if 0 <= numero < len(nombres):
            nombre_csv = nombres[numero]
            estado = "✓ OK"
        else:
            nombre_csv = "N/A"
            estado = "❌ Fuera de rango"
        
        print(f"{numero:<6} {imagen:<25} {nombre_csv:<25} {estado}")
    
    # Verificar específicamente Pablo Mogollon y Mauricio Ocampo
    print(f"\n🔍 VERIFICACIÓN ESPECÍFICA:")
    
    # Buscar Pablo Mogollon en el CSV
    pablo_index = None
    for i, nombre in enumerate(nombres):
        if "pablo" in nombre.lower() and "mogollon" in nombre.lower():
            pablo_index = i
            break
    
    if pablo_index is not None:
        print(f"   Pablo Mogollon está en la posición {pablo_index} del CSV")
        
        # Buscar la imagen correspondiente
        imagen_pablo = None
        for numero, imagen in imagenes:
            if numero == pablo_index:
                imagen_pablo = imagen
                break
        
        if imagen_pablo:
            print(f"   Debería corresponder a: {imagen_pablo}")
        else:
            print(f"   ❌ No hay imagen con número {pablo_index}")
    else:
        print(f"   ❌ Pablo Mogollon no encontrado en el CSV")
    
    # Buscar Mauricio Ocampo en el CSV
    mauricio_index = None
    for i, nombre in enumerate(nombres):
        if "mauricio" in nombre.lower() and "ocampo" in nombre.lower():
            mauricio_index = i
            break
    
    if mauricio_index is not None:
        print(f"   Mauricio Ocampo está en la posición {mauricio_index} del CSV")
        
        # Buscar la imagen correspondiente
        imagen_mauricio = None
        for numero, imagen in imagenes:
            if numero == mauricio_index:
                imagen_mauricio = imagen
                break
        
        if imagen_mauricio:
            print(f"   Debería corresponder a: {imagen_mauricio}")
        else:
            print(f"   ❌ No hay imagen con número {mauricio_index}")
    else:
        print(f"   ❌ Mauricio Ocampo no encontrado en el CSV")

if __name__ == "__main__":
    diagnosticar_correspondencia() 