import json
import sys
from pathlib import Path

import psycopg

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT / "src"))

from db import run_query
from llm import ask_llm
from prompt import SYSTEM_PROMPT

def is_correct(expected, rows):
    
    if not rows:
        return False

    is_number = expected.replace(".", "").isdigit()

    for cell in rows[0]:
        value = str(cell)
        if is_number and value == expected:
            return True
        if not is_number and expected.lower() in value.lower():
            return True

    return False

def main():

    with open(ROOT / "evals" / "questions.json", "r", encoding="utf-8") as f:
        questions = json.load(f)

    passed = 0

    for question in questions:
        
        print(f"Pregunta: {question}")
        
        sql = ask_llm(question["question"], SYSTEM_PROMPT).strip()


        print(f"Consulta SQL generada: {sql}")

        if sql == "NO_SQL":
            if question["expected"] == "NO_SQL":
                passed += 1
                print("OK\n")
            else:
                print("FAIL\n")
            continue
            
        try:
            rows, columns = run_query(sql)
        except psycopg.Error as e:
            print(f"Error al ejecutar la consulta SQL: {e}")
            continue

        data = [dict(zip(columns, row)) for row in rows]

        if is_correct(question["expected"], rows):
            passed += 1
            print("OK\n")
        else:
            print(f"FAIL: {data}\n")

    print(f"Resultados correctos: {passed}/{len(questions)}")

if __name__ == "__main__":
    main()

