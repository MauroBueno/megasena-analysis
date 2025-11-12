# 🎰 Análise da Mega Sena

Este projeto analisa dados históricos dos sorteios da Mega Sena usando Python e Pandas como "banco de dados". O objetivo é extrair insights estatísticos e padrões dos números sorteados.

## 📊 Características do Projeto

- **Tratamento de CSV como Banco de Dados**: Usa Pandas para consultas complexas nos dados da Mega Sena
- **Análise Estatística Completa**: Frequência de números, padrões temporais, estatísticas descritivas
- **Visualizações Interativas**: Gráficos e charts para facilitar a interpretação dos dados
- **Interface Orientada a Objetos**: Classe `MegaSenaDB` para facilitar as operações

## 🏗️ Estrutura do Projeto

```
├── data/                   # Arquivos de dados (CSV da Mega Sena)
├── src/                    # Código fonte
│   └── megasena_db.py     # Classe principal para análise
├── notebooks/              # Jupyter notebooks
│   └── analise_megasena.ipynb  # Notebook principal de análise
├── output/                 # Resultados e relatórios gerados
├── docs/                   # Documentação
├── .vscode/                # Configurações do VS Code
├── requirements.txt        # Dependências Python
└── README.md              # Este arquivo
```

## 🚀 Instalação e Configuração

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Instalação

1. Clone ou baixe este projeto
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

### Configuração dos Dados

1. Coloque o arquivo `megasena.csv` no diretório `data/`
2. O arquivo deve ter as colunas: `concurso`, `data`, `numeros`
3. Formato da data: DD/MM/AAAA
4. Números separados por vírgula: `02,08,28,34,41,49`

## 💻 Como Usar

### Uso Básico com Python

```python
from src.megasena_db import MegaSenaDB

# Carrega os dados
db = MegaSenaDB('data/megasena.csv')

# Informações gerais
db.info()

# Top 10 números mais sorteados
print(db.numeros_mais_sorteados(10))

# Busca sorteios com números específicos
sorteios = db.buscar_por_numeros([10, 25, 30])
print(sorteios)

# Gera gráfico de frequência
db.plot_frequencia_numeros()

# Exporta relatório para Excel
db.save_to_excel('output/relatorio_megasena.xlsx')
```

### Uso com Jupyter Notebook

1. Abra o arquivo `notebooks/analise_megasena.ipynb`
2. Execute as células sequencialmente
3. O notebook inclui setup completo do ambiente

## 🔍 Funcionalidades Principais

### Análises Disponíveis

- **Frequência de Números**: Quantas vezes cada número foi sorteado
- **Números Mais/Menos Sorteados**: Rankings de frequência
- **Filtros por Período**: Análise por ano, mês ou data específica
- **Busca por Números**: Encontra sorteios que contêm números específicos
- **Estatísticas Descritivas**: Média, desvio padrão, distribuições
- **Visualizações**: Gráficos de barras, histogramas, séries temporais

### Métodos da Classe MegaSenaDB

```python
# Métodos de consulta
db.frequencia_numeros()                    # Frequência de todos os números
db.numeros_mais_sorteados(top=10)         # Top números mais sorteados
db.numeros_menos_sorteados(top=10)        # Top números menos sorteados
db.get_sorteios_por_periodo(ano=2023)     # Filtra por período
db.buscar_por_numeros([1, 2, 3])          # Busca por números específicos

# Análises
db.estatisticas_gerais()                   # Estatísticas resumidas
db.info()                                  # Informações do dataset

# Visualização
db.plot_frequencia_numeros()               # Gráfico de frequência

# Exportação
db.save_to_excel('relatorio.xlsx')         # Salva em Excel
```

## 📈 Exemplos de Consultas

### 1. Análise de Frequência

```python
# Números que mais saíram em 2023
db_2023 = db.get_sorteios_por_periodo(ano=2023)
freq_2023 = db_2023.frequencia_numeros()
print(freq_2023.nlargest(6))  # Os 6 mais sorteados
```

### 2. Busca Específica

```python
# Sorteios que tiveram os números 10, 25 e 30
resultados = db.buscar_por_numeros([10, 25, 30])
print(f"Encontrados {len(resultados)} sorteios")
```

### 3. Comparação Temporal

```python
# Compara frequência entre anos
freq_2022 = db.get_sorteios_por_periodo(ano=2022).frequencia_numeros()
freq_2023 = db.get_sorteios_por_periodo(ano=2023).frequencia_numeros()
diferenca = freq_2023 - freq_2022
```

## 🛠️ Desenvolvimento

### Executar Testes

```bash
python src/megasena_db.py
```

### Jupyter Notebook

```bash
jupyter notebook notebooks/analise_megasena.ipynb
```

### VS Code Tasks

- **Ctrl+Shift+P** → "Tasks: Run Task" → "Run Mega Sena Analysis"

## 📋 Dependências

- **pandas**: Manipulação e análise de dados
- **matplotlib**: Visualizações básicas
- **seaborn**: Visualizações estatísticas avançadas
- **numpy**: Computação numérica
- **jupyter**: Notebooks interativos
- **openpyxl**: Exportação para Excel

## 🤝 Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 🎯 Próximos Passos

- [ ] Análise de padrões sequenciais
- [ ] Previsão usando machine learning
- [ ] Interface web com Streamlit
- [ ] API REST para consultas
- [ ] Análise de outros jogos da Caixa

## 📞 Suporte

Em caso de dúvidas ou problemas:

1. Verifique se todas as dependências estão instaladas
2. Certifique-se de que o arquivo CSV está no formato correto
3. Consulte os exemplos no Jupyter notebook

---

**Desenvolvido com ❤️ usando Python e Pandas**
