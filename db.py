from dotenv import load_dotenv
import psycopg 
import os

load_dotenv()

db_user = os.getenv("POSTGRES_USER")
db_password = os.getenv("POSTGRES_PASSWORD")
db_name = os.getenv("POSTGRES_DB")
db_host = os.getenv("POSTGRES_HOST")
db_port = os.getenv("POSTGRES_PORT")

def run_query(sql):
    with psycopg.connect(
        host=db_host,
        port=db_port,
        dbname=db_name,
        user=db_user,
        password=db_password,
        options="-c statement_timeout=5000"
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            columns = [desc[0] for desc in cur.description]
            return cur.fetchmany(100), columns

if __name__ == "__main__":
    result = run_query("""
        SELECT current_user, buyer_name, total_spent
        FROM marts.top_buyers
        ORDER BY total_spent DESC
        LIMIT 5
    """)
    print(result[0])
    print(result[1])






