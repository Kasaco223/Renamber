import os
import shutil

def limpiar_y_renombrar():
    """
    Script para limpiar la carpeta de imágenes renombradas y volver a ejecutar el proceso
    """
    
    output_folder = "Renombradas_Img"
    
    # Limpiar carpeta de imágenes renombradas
    if os.path.exists(output_folder):
        print(f"🗑️  Limpiando carpeta '{output_folder}'...")
        shutil.rmtree(output_folder)
        print(f"✓ Carpeta '{output_folder}' eliminada")
    
    # Crear carpeta vacía
    os.makedirs(output_folder)
    print(f"📁 Carpeta '{output_folder}' creada")
    
    # Ejecutar el script de renombrado
    print(f"\n🔄 Ejecutando script de renombrado...")
    import renombrar_imagenes
    renombrar_imagenes.renombrar_imagenes()
    
    print(f"\n✅ Proceso completado. Verifica los resultados en la carpeta '{output_folder}'")

if __name__ == "__main__":
    limpiar_y_renombrar() 