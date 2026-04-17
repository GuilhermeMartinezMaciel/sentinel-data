import os
from googleapiclient.discovery import build
from dotenv import load_dotenv

load_dotenv()

def buscar_comentarios(video_id):
    api_key = os.getenv("YT_API_KEY")
    youtube = build("youtube", "v3", developerKey=api_key)

    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=20,
        textFormat="plainText"
    )
    response = request.execute()

    # CRIANDO A LISTA PARA RETORNAR
    lista_comentarios = []
    
    for item in response['items']:
        texto = item['snippet']['topLevelComment']['snippet']['textDisplay']
        autor = item['snippet']['topLevelComment']['snippet']['authorDisplayName']
        # Aqui garantimos que a chave se chama 'texto'
        lista_comentarios.append({"autor": autor, "texto": texto})

    return lista_comentarios # IMPORTANTE: Isso envia os dados para o main.py