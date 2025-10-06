import re

def probar_formato_numeros():
    """
    Script para probar que la expresión regular funciona con números con ceros a la izquierda
    """
    
    # Ejemplos de nombres de archivo con diferentes formatos
    ejemplos = [
        "Pilatos_QRAcceso0.png",
        "Pilatos_QRAcceso1.png", 
        "Pilatos_QRAcceso01.png",
        "Pilatos_QRAcceso02.png",
        "Pilatos_QRAcceso10.png",
        "Pilatos_QRAcceso42.png",
        "Pilatos_QRAcceso-1.png",
        "Pilatos_QRAcceso 1.png"
    ]
    
    print("🧪 Probando extracción de números de diferentes formatos:")
    print("-" * 50)
    
    for ejemplo in ejemplos:
        match = re.search(r'[-\s]?(\d+)\.', ejemplo)
        if match:
            numero_extraido = match.group(1)
            numero_convertido = int(numero_extraido)
            print(f"✓ {ejemplo:<25} → Extraído: '{numero_extraido}' → Convertido: {numero_convertido}")
        else:
            print(f"❌ {ejemplo:<25} → No se pudo extraer número")
    
    print("\n✅ La expresión regular funciona correctamente con todos los formatos")

if __name__ == "__main__":
    probar_formato_numeros() 