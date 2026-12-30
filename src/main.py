from db import run_query
from llm import ask_llm
import psycopg
from prompt import SYSTEM_PROMPT, ANSWER_PROMPT

def answer_question(question, history=None):
    sql = ask_llm(history or question, SYSTEM_PROMPT).strip()

    if sql == "NO_SQL":
        return "No se puede generar una consulta SQL para esta pregunta."
    
    print(f"Consulta SQL generada: {sql}")

    try:
        rows, columns = run_query(sql)
    except psycopg.Error as e:
        print(f"Error al ejecutar la consulta SQL: {e}")
        return "Error al ejecutar la consulta SQL."

    data = [dict(zip(columns, row)) for row in rows]

    context = f"""
    Pregunta: {question}
    Consulta SQL: {sql}
    Resultados: {data}
    """

    answer = ask_llm(context, ANSWER_PROMPT)

    return answer

def main():
    while True:
        question = input("Ingrese su pregunta (o 'salir' para terminar): ")
        if question.lower() == "salir":
            break
        answer = answer_question(question)
        print(f"Respuesta: {answer}")

if __name__ == "__main__":
    main()