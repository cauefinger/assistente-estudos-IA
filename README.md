# Assistente de Estudos com IA

Assistente de terminal que tira dúvidas de programação e inteligência artificial, gera quizzes, corrige as respostas e mostra no que preciso melhorar.

É o meu primeiro projeto prático de IA. A ideia é, em vez de só *usar* uma IA, **entender como uma aplicação de IA funciona por dentro**, construindo cada peça passo a passo.

## Funcionalidades

- 💬 Conversa em português com um professor paciente
- 🧠 Memória: o histórico da conversa é salvo e retomado na próxima execução
- ❓ Quiz com 5 perguntas sobre o tema escolhido, gerado e corrigido pela IA, com explicação a cada resposta
- 📈 Registro dos erros do quiz e avaliação dos pontos a melhorar
- 🛡️ Mensagem de aviso quando a chamada à IA falha, sem derrubar o programa

## Tecnologias

- **Python 3.10+**
- **LangChain** com **LangChain-Groq 1.1.3**: integração com o modelo
- **Groq**: serviço que executa o modelo `openai/gpt-oss-120b`
- **Pydantic**: saída estruturada das perguntas e correções
- **JSON**: armazenamento do histórico e dos erros

## Como rodar

Pré-requisitos: Python 3.10 ou mais novo e uma chave de API gratuita da [Groq](https://console.groq.com/keys).

1. Clone o repositório e entre na pasta:

   ```bash
   git clone https://github.com/cauefinger/inteligencia-artificial-inicio.git
   cd inteligencia-artificial-inicio
   ```

2. Crie o ambiente virtual e instale as dependências:

   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1      # Windows (PowerShell)
   source .venv/bin/activate        # Linux / macOS
   pip install -r requirements.txt
   ```

3. Copie o `.env.example` para `.env` e coloque a sua chave no lugar de `sua_chave_aqui` (o `.env` nunca é commitado):

   ```bash
   cp .env.example .env
   ```

4. Inicie o assistente:

   ```bash
   python main.py
   ```

## Comandos

| Comando | O que faz |
|---|---|
| qualquer texto | Conversa com o professor |
| `/quiz tema` | Inicia um quiz, por exemplo `/quiz redes neurais` |
| `/erros` | Avalia os erros registrados nos quizzes |
| `sair` | Encerra o programa |

O histórico e os erros ficam na pasta `data/`, criada automaticamente. Para começar uma conversa do zero, apague `data/historico.json`.

## Estrutura

```
main.py                     ponto de entrada
service/professor.py        conversa e comandos
service/quiz.py             geração e correção do quiz
service/historico.py        memória da conversa
service/historico_erros.py  registro dos erros
service/llm.py              configuração do modelo
models/                     formatos das perguntas e correções (Pydantic)
```

## Próximos passos

- [ ] Ler e resumir arquivos de estudo
- [ ] Tool calling, para o assistente decidir sozinho quando usar cada ferramenta
- [ ] Transformar o assistente em uma API com FastAPI (`POST /chat`, `GET /erros`)
- [ ] Trocar o JSON por PostgreSQL no Docker
