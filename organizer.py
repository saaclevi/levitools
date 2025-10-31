import os
import shutil

try:
    desktop_path = os.path.join(os.environ['USERPROFILE'], 'Desktop')
except KeyError:
    desktop_path = os.path.expanduser("~/Desktop")

extension_to_folder = {
    ".clip": "Arte",
    ".sai": "Arte",
    ".sai2": "Arte",
    ".aseprite": "Arte",
    ".psd": "Arte",
    ".xcf": "Arte",
    ".ai": "Arte",
    ".svg": "Arte",
    ".blend": "Arte",
    ".brushset": "Arte",
    ".abr": "Arte",
    ".csp": "Arte",	
    ".sut": "Arte",
    
    ".mid": "FL Studio",
    ".fl": "FL Studio",
    ".wav": "FL Studio",
    
    ".jpg": "Imagens",
    ".png": "Imagens",
    ".jpeg": "Imagens",
    ".gif": "Imagens",
    ".bmp": "Imagens",

    ".pdf": "Documentos",
    ".docx": "Documentos",
    ".txt": "Documentos",
    ".xlsx": "Documentos",
    ".pptx": "Documentos",
    ".odt": "Documentos",
    ".ods": "Documentos",
    ".odp": "Documentos",
    ".csv": "Documentos",

    ".mp3": "Áudios",
    ".m4a": "Áudios",

    ".mp4": "Vídeos",
    ".avi": "Vídeos",
    ".mkv": "Vídeos",
    ".mov": "Vídeos",
    ".flv": "Vídeos",
    ".wmv": "Vídeos",
    ".3gp": "Vídeos",
    ".mpg": "Vídeos",
    ".mpeg": "Vídeos",
    ".m4v": "Vídeos",
    ".webm": "Vídeos",
    ".ogg": "Vídeos",

    ".zip": "Comprimidos",
    ".rar": "Comprimidos",
    ".7z": "Comprimidos",
    ".tar": "Comprimidos",

    ".exe": "Executáveis",
    ".msi": "Executáveis",
    ".apk": "Executáveis",
    ".jar": "Executáveis",
    ".sh": "Executáveis",

    ".py": "Scripts",
    ".c": "Scripts",
    ".cpp": "Scripts",
    ".java": "Scripts", 
    ".html": "Scripts",
    ".css": "Scripts",
    ".js": "Scripts",
    ".php": "Scripts",
    ".json": "Scripts",
    ".xml": "Scripts",
    ".sql": "Scripts",
    ".sh": "Scripts",
    ".bat": "Scripts",
    ".md": "Scripts",

    ".otf": "Fontes",
    ".ttf": "Fontes",
    ".woff": "Fontes",
}

def organize_files(base_path, extension_map): 
    if not os.path.exists(base_path):
        print(f"Caminho não encontrado: {base_path}")
        return

    for item in os.listdir(base_path): 
        item_path = os.path.join(base_path, item)
        if os.path.isfile(item_path):
            if item.lower() == "organizer.exe":
                continue
            ext = os.path.splitext(item)[1].lower()
            folder_name = extension_map.get(ext, "Outros")
            folder_path = os.path.join(base_path, folder_name)
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)
            
            destination_path = os.path.join(folder_path, item)
            if os.path.exists(destination_path):
                base, extension = os.path.splitext(item)
                counter = 1
                while os.path.exists(destination_path):
                    new_name = f"{base} ({counter}){extension}"
                    destination_path = os.path.join(folder_path, new_name)
                    counter += 1
            
            try:
                shutil.move(item_path, destination_path)
            except Exception as e:
                print(f"Erro ao mover {item_path} para {destination_path}: {e}")
        elif os.path.isdir(item_path):
            continue

organize_files(desktop_path, extension_to_folder)
