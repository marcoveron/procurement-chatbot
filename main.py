from db import run_query
from llm import ask_llm

def main():
    question = input("Pregunta: ")
    sql = ask_llm(question).strip()

    if sql == "NO_SQL":
        print("No se puede generar una consulta SQL para esta pregunta.")
        return
    
    print(f"Consulta SQL generada: {sql}")
    rows, columns = run_query(sql)
    print("resultado de la consulta:")
    for row in rows:
        print(dict(zip(columns, row)))

if __name__ == "__main__":
    main()