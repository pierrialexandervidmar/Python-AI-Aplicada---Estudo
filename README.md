```markdown
# Pipeline de Análise de Resenhas com LLM Local

Este projeto automatiza a extração, tradução e análise de sentimentos de avaliações (resenhas) de aplicativos utilizando Inteligência Artificial executada localmente. O script consome dados brutos estruturados de um arquivo de texto, envia-os para um modelo de linguagem (LLM) hospedado no **LM Studio** e formata as respostas estruturadas em objetos JSON.

## 🚀 Funcionalidades

- **Processamento em Lote:** Lê um arquivo de texto linha por linha.
- **Tradução Automática:** Traduz resenhas de qualquer idioma para o Português (PT-BR).
- **Análise de Sentimento:** Classifica a avaliação entre `Positiva`, `Negativa` ou `Neutra`.
- **Formatação Estruturada (JSON):** Limpa as respostas da IA descartando marcações Markdown para devolver um dicionário Python puro e utilizável.
- **Streaming de Resposta:** Exibe o processamento do texto em tempo real no terminal, reduzindo a percepção de latência.

## 📁 Estrutura do Projeto

```text
PYTHON-IA/
│
├── .venv/                  # Ambiente virtual Python
├── resenha_chatgpt.txt     # Arquivo fonte com os dados brutos das resenhas
├── chamada_llm.py          # Módulo de integração e tratamento com a API do LM Studio
└── main.py                 # Script principal que orquestra a leitura e fluxo de dados

```

## 🛠️ Pré-requisitos

1. **Python 3.10 ou superior** instalado.
2. **LM Studio** instalado e configurado.
3. Modelo carregado no LM Studio (recomendado: `google/gemma-4-e4b` ou similar).

---

## 🔧 Configuração do Ambiente

### 1. Clonar ou Acessar o Diretório

No seu terminal (ex: Git Bash), navegue até a pasta do projeto:

```bash
cd /c/projetos/alura/Python-IA

```

### 2. Ativar o Ambiente Virtual (`.venv`)

* **No Windows (Git Bash / MINGW64):**
```bash
source .venv/Scripts/activate

```


* **No Windows (Prompt de Comando/CMD):**
```cmd
.venv\Scripts\activate.bat

```



### 3. Instalar as Dependências

Com o ambiente virtual ativo, instale o SDK oficial da OpenAI:

```bash
pip install openai

```

---

## 💻 Configuração do LM Studio

1. Abra o **LM Studio**.
2. Faça o download e carregue o modelo desejado (ex: `google/gemma-4-e4b`).
3. Vá até a aba de **Local Server** (ícone de seta/computador na lateral).
4. Altere a porta se necessário (o padrão do projeto utiliza `:1234`).
5. Clique em **Start Server**.
6. Certifique-se de que o servidor está escutando em `http://127.0.0.1:1234`.

---

## 🎯 Como Executar

Garanta que o arquivo `resenha_chatgpt.txt` contenha dados no formato esperado (ex: `ID$Nome$Texto da Resenha`) e execute o script principal:

```bash
python main.py

```

O terminal exibirá o progresso da análise técnica de cada linha em tempo real e montará uma lista de objetos JSON prontos para serem salvos em um banco de dados ou arquivo `.json`.

## 🛡️ Tratamento de Erros Implementado

O projeto conta com barreiras de segurança contra falhas comuns de LLMs locais:

* **`APIConnectionError`**: Captura falhas caso o LM Studio esteja desligado.
* **`NoneType` Stream Handler**: Previne quebras no final da transmissão quando a API envia tokens vazios de encerramento.
* **Markdown Cleaner**: Remove tags ````json` adicionadas automaticamente por modelos de chat, evitando falhas de decodificação no `json.loads()`.

```

```