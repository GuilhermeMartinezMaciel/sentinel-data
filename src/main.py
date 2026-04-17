import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from ingestion import buscar_comentarios
from processing import processar_dados

def executar_pipeline(video_id):
    # 1. Coleta (Ingestion)
    print("Iniciando coleta...")
    dados_brutos = buscar_comentarios(video_id)
    
    # 2. Processamento (Processing)
    print("Analisando sentimentos...")
    df = processar_dados(dados_brutos)
    
    # 3. Banco de Dados (SQL)
    print("Guardando no SQLite...")
    conn = sqlite3.connect('projeto_bigdata.db')
    df.to_sql('sentimentos_youtube', conn, if_exists='replace', index=False)
    
    # Teste de Query SQL (Para mostrar no LinkedIn)
    query = "SELECT sentimento, count(*) as total FROM sentimentos_youtube GROUP BY sentimento"
    res_sql = pd.read_sql(query, conn)
    print("\nResultado da Query SQL:")
    print(res_sql)
    
    # 4. Visualização (Gráfico)
    print("\nGerando gráfico...")
    res_sql.set_index('sentimento').plot(kind='bar', color=['red', 'gray', 'green'])
    plt.title(f'Análise de Sentimento - Vídeo: {video_id}')
    plt.ylabel('Quantidade de Comentários')
    plt.savefig('resultado_analise.png') # Salva a imagem para o seu post
    print("Gráfico salvo como 'resultado_analise.png'!")
    
    conn.close()

if __name__ == "__main__":
    # Use o ID do vídeo que testamos antes
    executar_pipeline("dQw4w9WgXcQ")