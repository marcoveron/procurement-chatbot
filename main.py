from db import run_query
from llm import ask_llm
from prompt import SYSTEM_PROMPT, ANSWER_PROMPT

def main():
    question = input("Pregunta: ")
    sql = ask_llm(question, SYSTEM_PROMPT).strip()

    if sql == "NO_SQL":
        print("No se puede generar una consulta SQL para esta pregunta.")
        return
    
    print(f"Consulta SQL generada: {sql}")
    rows, columns = run_query(sql)
    
    data = [dict(zip(columns, row)) for row in rows]

    context = f"""
    Pregunta: {question}
    Consulta SQL: {sql}
    Resultados: {data}
    """

    answer = ask_llm(context, ANSWER_PROMPT)
    print(f"Respuesta: {answer}")

if __name__ == "__main__":
    main()