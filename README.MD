# SentinelData - YouTube Sentiment Pipeline 📊

Este projeto é um pipeline de Engenharia de Dados que extrai comentários do YouTube, realiza análise de sentimento utilizando NLP (Processamento de Linguagem Natural) e armazena os resultados em um banco de dados SQL.

## 🚀 Tecnologias Utilizadas
- **Python 3.14**
- **Pandas**: Manipulação e estruturação de dados.
- **TextBlob**: Análise de sentimento.
- **SQLite**: Armazenamento relacional dos dados processados.
- **Matplotlib**: Geração de insights visuais.
- **YouTube Data API v3**: Coleta de dados em tempo real.

## 🛠️ Como o projeto funciona
1. **Ingestão**: O script `ingestion.py` conecta-se à API do Google e coleta os comentários.
2. **Processamento**: O `processing.py` limpa o texto e define o score de sentimento (Positivo, Negativo ou Neutro).
3. **Persistência**: Os dados são salvos em uma tabela SQL para futuras consultas.
4. **Visualização**: O sistema gera um gráfico automático dos resultados.

## 📈 Exemplo de Resultado
O pipeline gera um gráfico de barras (`resultado_analise.png`) que resume o humor do público em relação ao vídeo analisado.