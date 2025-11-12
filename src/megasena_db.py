"""
Mega Sena Data Processor
========================

Este módulo contém a classe principal para processar e analisar dados da Mega Sena.
Trata o CSV como um banco de dados usando Pandas.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
from typing import List, Dict, Tuple, Optional


class MegaSenaDB:
    """
    Classe para tratar dados da Mega Sena como um banco de dados usando Pandas.
    """
    
    def __init__(self, csv_file: str):
        """
        Inicializa o banco de dados da Mega Sena.
        
        Args:
            csv_file (str): Caminho para o arquivo CSV com os dados
        """
        self.df = None
        self.csv_file = csv_file
        self._load_data()
        
    def _load_data(self):
        """Carrega e processa os dados do CSV."""
        try:
            # Carrega o CSV - o problema é que os números estão separados por vírgula
            # Vamos ler linha por linha para processar corretamente
            print("🔄 Carregando arquivo CSV...")
            
            # Primeira tentativa: ler como está
            with open(self.csv_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            # Processa as linhas
            data_rows = []
            header = lines[0].strip().split(',')
            
            for line in lines[1:]:
                parts = line.strip().split(',')
                if len(parts) >= 8:  # concurso, data, e 6 números
                    concurso = int(parts[0])
                    data_str = parts[1]
                    numeros = [int(x.strip()) for x in parts[2:8]]  # próximos 6 números
                    numeros_str = ','.join([f"{n:02d}" for n in numeros])
                    
                    data_rows.append({
                        'concurso': concurso,
                        'data': data_str,
                        'numeros': numeros_str,
                        'num_1': numeros[0],
                        'num_2': numeros[1], 
                        'num_3': numeros[2],
                        'num_4': numeros[3],
                        'num_5': numeros[4],
                        'num_6': numeros[5]
                    })
            
            # Cria DataFrame
            self.df = pd.DataFrame(data_rows)
            
            # Converte a coluna de data com tratamento de erro
            print("🔄 Convertendo datas...")
            self.df['data'] = pd.to_datetime(self.df['data'], format='%d/%m/%Y', errors='coerce')
            
            # Remove linhas com datas inválidas
            self.df = self.df.dropna(subset=['data'])
            
            # Adiciona colunas derivadas
            self.df['ano'] = self.df['data'].dt.year
            self.df['mes'] = self.df['data'].dt.month
            self.df['dia_semana'] = self.df['data'].dt.dayofweek
            
            print(f"✅ Dados carregados: {len(self.df)} sorteios")
            
        except Exception as e:
            print(f"❌ Erro ao carregar dados: {e}")
            import traceback
            traceback.print_exc()
            
    def info(self) -> None:
        """Mostra informações gerais sobre os dados."""
        if self.df is None or len(self.df) == 0:
            print("❌ Dados não carregados")
            return
            
        print("📊 INFORMAÇÕES DOS DADOS DA MEGA SENA")
        print("=" * 40)
        print(f"Total de sorteios: {len(self.df)}")
        
        # Trata as datas com cuidado
        try:
            data_min = self.df['data'].min()
            data_max = self.df['data'].max()
            if pd.notna(data_min) and pd.notna(data_max):
                print(f"Período: {data_min.strftime('%d/%m/%Y')} a {data_max.strftime('%d/%m/%Y')}")
            else:
                print("Período: Datas não disponíveis")
        except Exception as e:
            print(f"Período: Erro ao processar datas - {e}")
            
        print(f"Concursos: {self.df['concurso'].min()} a {self.df['concurso'].max()}")
        print("\nPrimeiros 5 registros:")
        print(self.df[['concurso', 'data', 'numeros']].head())
        
    def get_sorteios_por_periodo(self, ano: Optional[int] = None, mes: Optional[int] = None) -> pd.DataFrame:
        """
        Filtra sorteios por período.
        
        Args:
            ano (int, optional): Ano desejado
            mes (int, optional): Mês desejado (1-12)
            
        Returns:
            pd.DataFrame: DataFrame filtrado
        """
        if self.df is None or len(self.df) == 0:
            return pd.DataFrame()
            
        df_filtrado = self.df.copy()
        
        if ano:
            df_filtrado = df_filtrado[df_filtrado['ano'] == ano]
        if mes:
            df_filtrado = df_filtrado[df_filtrado['mes'] == mes]
            
        return df_filtrado
        
    def frequencia_numeros(self) -> pd.Series:
        """
        Calcula a frequência de cada número sorteado.
        
        Returns:
            pd.Series: Frequência de cada número (1-60)
        """
        # Coleta todos os números sorteados
        todos_numeros = []
        for col in [f'num_{i+1}' for i in range(6)]:
            todos_numeros.extend(self.df[col].tolist())
            
        # Calcula frequência
        freq = pd.Series(todos_numeros).value_counts().sort_index()
        
        # Garante que todos os números de 1 a 60 estejam presentes
        numeros_completos = pd.Series(0, index=range(1, 61))
        numeros_completos.update(freq)
        
        return numeros_completos
        
    def numeros_mais_sorteados(self, top: int = 10) -> pd.Series:
        """
        Retorna os números mais sorteados.
        
        Args:
            top (int): Quantidade de números para retornar
            
        Returns:
            pd.Series: Top números mais sorteados
        """
        freq = self.frequencia_numeros()
        return freq.nlargest(top)
        
    def numeros_menos_sorteados(self, top: int = 10) -> pd.Series:
        """
        Retorna os números menos sorteados.
        
        Args:
            top (int): Quantidade de números para retornar
            
        Returns:
            pd.Series: Top números menos sorteados
        """
        freq = self.frequencia_numeros()
        return freq.nsmallest(top)
        
    def buscar_por_numeros(self, numeros: List[int]) -> pd.DataFrame:
        """
        Busca sorteios que contenham determinados números.
        
        Args:
            numeros (List[int]): Lista de números para buscar
            
        Returns:
            pd.DataFrame: Sorteios que contêm os números especificados
        """
        # Cria condição para cada número
        condicoes = []
        for num in numeros:
            condicao = (
                (self.df['num_1'] == num) | 
                (self.df['num_2'] == num) | 
                (self.df['num_3'] == num) | 
                (self.df['num_4'] == num) | 
                (self.df['num_5'] == num) | 
                (self.df['num_6'] == num)
            )
            condicoes.append(condicao)
        
        # Combina condições (OR - pelo menos um número deve estar presente)
        condicao_final = condicoes[0]
        for condicao in condicoes[1:]:
            condicao_final = condicao_final | condicao
            
        return self.df[condicao_final][['concurso', 'data', 'numeros']]
        
    def estatisticas_gerais(self) -> Dict:
        """
        Calcula estatísticas gerais dos sorteios.
        
        Returns:
            Dict: Dicionário com estatísticas
        """
        freq = self.frequencia_numeros()
        
        stats = {
            'total_sorteios': len(self.df),
            'numero_mais_sorteado': freq.idxmax(),
            'maior_frequencia': freq.max(),
            'numero_menos_sorteado': freq.idxmin(),
            'menor_frequencia': freq.min(),
            'media_frequencia': freq.mean(),
            'desvio_padrao_frequencia': freq.std()
        }
        
        return stats
        
    def plot_frequencia_numeros(self, figsize: Tuple[int, int] = (15, 8)) -> None:
        """
        Plota a frequência dos números sorteados.
        
        Args:
            figsize (Tuple[int, int]): Tamanho da figura
        """
        freq = self.frequencia_numeros()
        
        plt.figure(figsize=figsize)
        bars = plt.bar(freq.index, freq.values, color='skyblue', edgecolor='navy', alpha=0.7)
        
        # Destaca os números mais e menos sorteados
        max_freq = freq.max()
        min_freq = freq.min()
        
        for bar, valor in zip(bars, freq.values):
            if valor == max_freq:
                bar.set_color('green')
            elif valor == min_freq:
                bar.set_color('red')
                
        plt.title('Frequência dos Números da Mega Sena', fontsize=16, fontweight='bold')
        plt.xlabel('Números', fontsize=12)
        plt.ylabel('Frequência', fontsize=12)
        plt.xticks(range(1, 61, 5))
        plt.grid(True, alpha=0.3)
        
        # Adiciona linha da média
        plt.axhline(y=freq.mean(), color='orange', linestyle='--', 
                   label=f'Média: {freq.mean():.1f}')
        plt.legend()
        
        plt.tight_layout()
        plt.show()
        
    def save_to_excel(self, filename: str) -> None:
        """
        Salva os dados processados em um arquivo Excel.
        
        Args:
            filename (str): Nome do arquivo Excel
        """
        try:
            with pd.ExcelWriter(filename, engine='openpyxl') as writer:
                # Dados principais
                self.df.to_excel(writer, sheet_name='Sorteios', index=False)
                
                # Frequência dos números
                freq = self.frequencia_numeros()
                freq.to_excel(writer, sheet_name='Frequencia_Numeros')
                
                # Estatísticas
                stats = self.estatisticas_gerais()
                pd.DataFrame([stats]).to_excel(writer, sheet_name='Estatisticas', index=False)
                
            print(f"✅ Dados salvos em: {filename}")
            
        except Exception as e:
            print(f"❌ Erro ao salvar arquivo: {e}")


# Função de conveniência para uso rápido
def criar_banco_megasena(csv_file: str) -> MegaSenaDB:
    """
    Função de conveniência para criar uma instância do banco de dados.
    
    Args:
        csv_file (str): Caminho para o arquivo CSV
        
    Returns:
        MegaSenaDB: Instância do banco de dados
    """
    return MegaSenaDB(csv_file)


if __name__ == "__main__":
    # Exemplo de uso
    db = MegaSenaDB("megasena.csv")
    db.info()
    
    print("\n📈 Top 10 números mais sorteados:")
    print(db.numeros_mais_sorteados())
    
    print("\n📉 Top 10 números menos sorteados:")
    print(db.numeros_menos_sorteados())