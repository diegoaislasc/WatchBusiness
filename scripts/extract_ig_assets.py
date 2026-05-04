import os
import shutil
import glob
import subprocess
import sys

def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

try:
    import instaloader
except ImportError:
    print("Instalando instaloader...")
    install("instaloader")
    import instaloader

def extract_assets():
    print("Iniciando Instaloader...")
    # Configurar instaloader para no descargar videos ni metadatos basura
    L = instaloader.Instaloader(
        download_videos=False, 
        save_metadata=False, 
        download_comments=False,
        post_metadata_txt_pattern=""
    )

    post_shortcode = "DW6vW7xCGIS"
    target_dir = "temp_ig_assets"
    
    if os.path.exists(target_dir):
        shutil.rmtree(target_dir)

    print(f"Descargando post {post_shortcode}...")
    try:
        post = instaloader.Post.from_shortcode(L.context, post_shortcode)
        L.download_post(post, target=target_dir)
    except Exception as e:
        print(f"Error descargando el post: {e}")
        return

    # Buscar todas las imagenes descargadas y ordenarlas numéricamente
    import re
    def tryint(s):
        try:
            return int(s)
        except:
            return s
    def alphanum_key(s):
        return [tryint(c) for c in re.split('([0-9]+)', s)]

    files = sorted(glob.glob(f"{target_dir}/*.jpg"), key=alphanum_key)
    # Algunas veces Instaloader baja una imagen extra de cover. Nos quedamos con las últimas 10 si hay más de 10
    if len(files) > 10:
        files = files[-10:]
        
    print(f"Encontradas {len(files)} imágenes.")

    characters = [
        "01-tony-montana.jpg",
        "02-jordan-belfort.jpg",
        "03-howard-ratner.jpg",
        "04-michael-corleone.jpg",
        "05-henry-hill.jpg",
        "06-frank-lucas.jpg",
        "07-benoit-blanc.jpg",
        "08-michael-delaney.jpg",
        "09-pete-mitchell.jpg",
        "10-the-driver.jpg"
    ]

    final_dir = os.path.join("assets", "images", "characters")
    os.makedirs(final_dir, exist_ok=True)

    print("Renombrando y moviendo imágenes...")
    for i, f in enumerate(files):
        if i < len(characters):
            new_name = characters[i]
            dest = os.path.join(final_dir, new_name)
            shutil.move(f, dest)
            print(f" {f} -> {dest}")

    # Limpiar
    if os.path.exists(target_dir):
        shutil.rmtree(target_dir)
    
    print("¡Proceso completado con éxito!")

if __name__ == "__main__":
    extract_assets()
