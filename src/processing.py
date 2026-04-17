import pandas as pd
from textblob import TextBlob

def processar_dados(lista_comentarios):
    # Transforma a lista em uma tabela (DataFrame)
    df = pd.DataFrame(lista_comentarios)
    
    # Função para calcular o sentimento (-1 é triste/bravo, 1 é feliz)
    def calcular_polaridade(texto):
        # O TextBlob funciona melhor em inglês, mas serve para o nosso teste
        return TextBlob(texto).sentiment.polarity

    # Criando as colunas de análise
    df['score'] = df['texto'].apply(calcular_polaridade)
    
    # Classificando
    df['sentimento'] = df['score'].apply(
        lambda x: 'Positivo' if x > 0.3 else ('Negativo' if x < 0 else 'Neutro')
    )
    
    return df

if __name__ == "__main__":
    # Teste rápido com dados manuais
    teste = [
        {"autor": "Guilherme", "texto": "Esse projeto de Big Data é incrível!"},
        {"autor": "User2", "texto": "Não gostei muito, achei difícil."},
    ]
    resultado = processar_dados(teste)
    print(resultado[['texto', 'sentimento']])