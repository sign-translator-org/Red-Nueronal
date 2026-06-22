import os
import shutil
from collections import defaultdict

# Carpeta origen y destino
source_folder = "FOTOS"
dest_folder = "FOTOS_ORGANIZADAS"

# Crear carpeta de destino
os.makedirs(dest_folder, exist_ok=True)

# Diccionario para agrupar imágenes por letra
imagenes_por_letra = defaultdict(list)

# Leer todos los archivos
for file in os.listdir(source_folder):
    if file.endswith('.jpg'):
        # Extraer la letra (ej: "A (36).jpg" -> "A")
        letra = file.split(' ')[0]
        imagenes_por_letra[letra].append(file)

# Mostrar cuántas imágenes tiene cada letra
print("📊 Imágenes encontradas por letra:")
for letra in sorted(imagenes_por_letra.keys()):
    count = len(imagenes_por_letra[letra])
    print(f"  {letra}: {count} imágenes")

# Crear subcarpetas por letra y copiar imágenes
for letra, archivos in imagenes_por_letra.items():
    letra_folder = os.path.join(dest_folder, letra)
    os.makedirs(letra_folder, exist_ok=True)
    
    for i, archivo in enumerate(archivos):
        src = os.path.join(source_folder, archivo)
        dst = os.path.join(letra_folder, f"{letra}_{i+1:03d}.jpg")
        shutil.copy2(src, dst)
    
    print(f"✅ Letra {letra}: {len(archivos)} imágenes copiadas")

print(f"\n🎉 Imágenes organizadas en {dest_folder}/")
print("📁 Estructura creada:")
for letra in sorted(imagenes_por_letra.keys()):
    print(f"  {dest_folder}/{letra}/")
