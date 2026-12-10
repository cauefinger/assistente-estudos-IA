from models.correcao import Correcao
from models.quiz import Quiz
from service.historico_erros import salvar_erro_historico
from service.llm import llm


def gerar_perguntas(tema, quantidade=5):
    gerador = llm.with_structured_output(Quiz)
    quiz = gerador.invoke(
        f"Crie {quantidade} perguntas curtas sobre {tema} para um estudante de programação. "
        "Para cada uma, dê o gabarito e o tópico específico."
    )
    return quiz.perguntas


def corrigir_resposta(enunciado, gabarito, resposta_aluno):
    juiz = llm.with_structured_output(Correcao)
    return juiz.invoke(
        f"Pergunta: {enunciado}\nGabarito: {gabarito}\nResposta do aluno: {resposta_aluno}\n"
        "Avalie se a resposta do aluno está correta."
    )


def iniciar_quiz(tema):
    try:
        perguntas = gerar_perguntas(tema)
    except Exception as erro:
        print(f"Não consegui gerar o quiz agora ({type(erro).__name__}). Tente novamente mais tarde.")
        return

    acertos = 0
    erros = 0

    for numero, pergunta in enumerate(perguntas, start=1):
        resposta_aluno = input(f"\n{numero}. {pergunta.enunciado}\n> ").strip()

        try:
            correcao = corrigir_resposta(pergunta.enunciado, pergunta.gabarito, resposta_aluno)
        except Exception as erro:
            print(f"Não consegui corrigir esta resposta ({type(erro).__name__}). Ela não vai contar.")
            continue

        if correcao.correta:
            acertos += 1
        else:
            erros += 1
            salvar_erro_historico(pergunta, resposta_aluno)

        print(correcao.explicacao)

    print(f"\nQuiz encerrado! Você acertou {acertos} e errou {erros}.")
