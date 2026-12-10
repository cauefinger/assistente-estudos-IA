from service.historico import carregar_historico, salvar_historico
from service.historico_erros import carregar_erros
from service.llm import llm
from service.quiz import iniciar_quiz

SYSTEM = (
    "Você é um professor paciente de programação, especialista em Inteligência Artificial. "
    "Explique sempre em português e tire as dúvidas do aluno. "
    "Não cumprimente, a não ser que o aluno cumprimente primeiro."
)

# Quantas mensagens anteriores vão junto em cada pergunta, para a conversa não estourar o limite do modelo.
MAX_MENSAGENS = 20


def conversar():
    print(
        "Iniciando a conversa com seu professor de Inteligência Artificial!\n"
        "Comandos: '/quiz tema' para um quiz, '/erros' para ver onde melhorar e 'sair' para encerrar."
    )

    historico = carregar_historico()

    while True:
        try:
            entrada = input("Você: ").strip()
        except (KeyboardInterrupt, EOFError):
            break

        comando = entrada.lower()

        if not entrada:
            continue

        if comando == "sair":
            break

        if comando == "/quiz" or comando.startswith("/quiz "):
            tema = entrada[len("/quiz"):].strip()
            if tema:
                iniciar_quiz(tema)
            else:
                print("Informe o tema, por exemplo: /quiz redes neurais")
            continue

        if comando == "/erros":
            avaliar_erros()
            continue

        responder(historico, entrada)

    print("Até a próxima!")


def responder(historico, entrada):
    mensagens = [("system", SYSTEM)] + historico[-MAX_MENSAGENS:] + [("human", entrada)]

    try:
        resposta = llm.invoke(mensagens)
    except Exception as erro:
        print(f"Não consegui falar com o professor agora ({type(erro).__name__}). Tente novamente mais tarde.")
        return

    historico.append(("human", entrada))
    historico.append(("ai", resposta.content))
    salvar_historico(historico)

    print("Professor:", resposta.content)


def avaliar_erros():
    erros = carregar_erros()

    if not erros:
        print("Você não tem erros registrados ainda. Faça um /quiz para testar seus conhecimentos!")
        return

    try:
        resposta = llm.invoke(
            f"Estes são os erros registrados do aluno nos quizzes: {erros}\n"
            "Monte uma avaliação com base nesses erros e explique onde ele precisa melhorar."
        )
    except Exception as erro:
        print(f"Não consegui falar com o professor agora ({type(erro).__name__}). Tente novamente mais tarde.")
        return

    print("Professor:", resposta.content)
