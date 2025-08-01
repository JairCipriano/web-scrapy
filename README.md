# 📊 Projetos de Coleta de Dados com Python e Scrapy

Este repositório reúne projetos de **Web Scraping** desenvolvidos em **Python** com o framework **Scrapy**, com foco em automação de coleta de dados, processos de **ETL** e geração de datasets estruturados para análises de mercado e inteligência competitiva.

---

## 📚 Conteúdo

- [🕸️ Projeto 1: Coleta de Dados de E-commerce com Scrapy](#-projeto-1-coleta-de-dados-de-e-commerce-com-scrapy)

---

# 🕸️ Projeto 1: Coleta de Dados de E-commerce com Scrapy

## 📝 Descrição

Este projeto automatiza a extração de informações de produtos do **Mercado Livre**. O crawler navega pelas páginas de busca, coleta campos como título, preço, link e atributos adicionais (estado, localização) e gera um arquivo CSV padronizado.

---

## 🎯 Objetivos

- Extrair dados relevantes de anúncios online de forma escalável.
- Implementar lógica de retries e tratamento de erros para robustez.
- Gerar datasets prontos para análise de precificação dinâmica e monitoramento de concorrência.

---

## ▶️ Execução

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/web-scrapy.git && cd web-scrapy
   ```
2. Crie e ative o ambiente virtual:
   ```bash
   python -m venv .venv && source .venv/bin/activate
   ```
3. Instale as dependências:
   ```bash
   pip install scrapy pandas
   ```
4. Execute o Spider principal:
   ```bash
   scrapy crawl mercadolivre -o produtos.csv
   ```
5. Após a coleta, aplique os scripts em `transformacao/` para limpeza e enriquecimento dos dados.

---

## 💡 Impacto

- **Velocidade**: coleta em massa de centenas de produtos em minutos.
- **Qualidade**: dados tratados e exportados em CSV limpo.
- **Escalabilidade**: fácil adaptação para novas categorias ou sites.

---

## ⚙️ Tecnologias Utilizadas

- Python
- Scrapy
- Pandas
- CSV

---

## 📁 Estrutura do Projeto

```
web-scrapy/
├── scrapy.cfg                  # Configuração global do Scrapy
├── .venv/                      # Ambiente virtual Python
├── coleta/                     # Módulo principal do crawler
│   ├── items.py                # Definição dos campos extraídos
│   ├── middlewares.py          # Middlewares customizados
│   ├── pipelines.py            # Processamento e exportação em CSV
│   ├── settings.py             # Configurações do Scrapy
│   └── spiders/
│       └── mercadolivre.py     # Spider para Mercado Livre
├── transformacao/              # Scripts de pós-processamento dos dados
├── dashboard/                  # Exemplos de visualizações (Power BI, Jupyter)
├── produtos.csv                # Resultado bruto da coleta
└── LICENSE                     # Licença MIT
```

---

## 👨‍💻 Desenvolvedor

Jair Cipriano\
📧 [jaircipriano69@gmail.com](mailto\:jaircipriano69@gmail.com)

---

## 📜 Licença

Projeto sob licença [MIT](LICENSE).

