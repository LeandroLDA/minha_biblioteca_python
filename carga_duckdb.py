import duckdb
import pandas as pd
import re
import unicodedata

def carrega_dados_parquet(conexao, caminho, nome_tabela):
    """Carrega dados parquet

    Args:
        con (conexão db): Conexão com o duckDB
        caminho (str): Caminho onde os dados parquet estão.
        nome_tabela (str): Nome que será dados à tabela.
    """
    
    conexao.execute(f"""
                    CREATE OR REPLACE TABLE {nome_tabela} AS
                    SELECT * FROM '{caminho}';
                    """)
    print(f"Tabela {nome_tabela} -> OK")
    
def carrega_dados_excel(conexao, caminho, prefixo_tabela="dim"):
    """Transforma excel em tabelas duckdb.

    Esta função lê iterativamente todas as abas da 
    planilha transformando cada aba em uma tabela.
    Todos os caracters especiais são normalizados com o uso de underline( _ ).
    
    Args:
        conexao (conexão): Conexão com o banco de dados duckdb.
        caminho (Path str): Path onde está o arquivo excel.
        prefixo_tabela (str, optional): Prefixo de cada tabela que faz referência ao excel original. O padrão é "dim".
    """
    
    dados = pd.read_excel(caminho, sheet_name=None)
    
    for nome_aba, df_aba in dados.items():
        aba = nome_aba.replace("&", "e")
        aba = unicodedata.normalize('NFKD', nome_aba).encode('ASCII', 'ignore').decode('utf-8')
        aba  = aba .strip().lower().replace(" ", "_").replace("-", "_")
        aba  = re.sub(r'[^a-z0-9_]', '_', aba )
        aba  = re.sub(r'_+', '_', aba ).strip('_')
        nome_tabela = f"{prefixo_tabela}_{aba}"
        
        conexao.execute(f"""
                        CREATE OR REPLACE TABLE {nome_tabela} AS
                        SELECT * FROM df_aba;
                        """)
        print(f"Tabela {nome_tabela} criada a partir da aba {nome_aba} -> OK ")
    