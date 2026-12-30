# Paraguay Procurement Chatbot

Ask questions in Spanish about Paraguay's 2025 public procurement and get answers backed by real data. An LLM turns each question into SQL, the query runs on PostgreSQL, and the result comes back as a short answer.

Built on top of [paraguay-procurement-pipeline](https://github.com/marcoveron/paraguay-procurement-pipeline), which loads and cleans the open data published by the DNCP, Paraguay's public procurement agency.

<!-- Demo: save the GIF as docs/images/demo.gif and replace this line with ![Demo](docs/images/demo.gif) -->

```
User: quien gano mas?
Bot:  CASA BOLLER S.A. fue quien más ganó, con 2,03 billones de guaraníes.

User: y el segundo?
Bot:  El segundo proveedor es Trafigura Pte Ltd, con 1,44 billones de guaraníes.
```

## How it works

```
question + recent messages
        │
        ▼
  1. LLM writes one SQL query     (or NO_SQL if the data can't answer it)
        │
        ▼
     PostgreSQL runs the query    (read-only role)
        │
        ▼
  2. LLM writes the answer        (from the question, the SQL and the rows)
```

- **Two steps.** The model never answers from memory: the second call is told to use only the rows the query returned.
- **Follow-up questions.** The last 6 messages are sent with each question, so "y el segundo?" makes sense.
- **Out-of-scope questions.** If the tables can't answer, the model returns `NO_SQL` and no query runs.

**Stack:** Python, PostgreSQL, Streamlit, psycopg 3, OpenAI SDK with a model hosted on Microsoft Foundry.

## Safety

The SQL is written by a model, so the database does not trust it:

- **Read-only role:** it can only `SELECT`, and only on the `marts` schema. Writes and access to other schemas are rejected by PostgreSQL itself, not by the prompt.
- **5-second timeout** on every query.
- **100-row limit** on the results sent to the model.

## Evals

`evals/` holds 10 questions with known answers, including two the bot must refuse. The script checks the data returned by the generated SQL, not the wording of the answer.

The first runs scored 9/10 and 8/10. The failures exposed a row without a buyer that was being counted as an entity, and an ambiguous test question. After fixing both, it scored 10/10.

It is a small set, meant to catch regressions when a prompt changes, not to measure general accuracy.

## How to run

Requirements: Python 3.10+, `psql`, a model deployed on Microsoft Foundry, and the [pipeline](https://github.com/marcoveron/paraguay-procurement-pipeline) database loaded and running.

```bash
# 1. Install dependencies
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. Create the read-only role (connect as the pipeline's admin user)
psql -h localhost -p 5421 -U dncp -d dncp \
  -v readonly_password='choose_a_password' -f sql/01_readonly_role.sql

# 3. Configure credentials, using readonly_role and the password from step 2
cp .env.example .env

# 4. Start the app
streamlit run src/app.py
```

To run the evals: `python evals/run_evals.py`

## Repository structure

```
├── src/
│   ├── app.py       Streamlit chat
│   ├── main.py      question → SQL → answer (also runs in the terminal)
│   ├── llm.py       LLM client
│   ├── db.py        read-only queries
│   └── prompt.py    prompts for both steps
├── evals/           test questions and runner
├── sql/             read-only role
└── .env.example     credentials template
```

## Limitations

- Only 2025 data, and only three summary tables: top buyers, top suppliers and competition by procurement method. It can't look up individual tenders.
- Amounts are in guaraníes (PYG). Awards tagged in USD are excluded because many are mislabeled at the source.
- The model can still write a valid query that answers the wrong question.

## Next steps

- More tables, to answer questions about individual tenders.
- More evals, including follow-up questions and lists.
- Show the generated SQL in the interface.
