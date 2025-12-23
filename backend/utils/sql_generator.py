import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

import re

def quote_columns(sql, schema):
    cols = [col.split(" (")[0] for col in schema.split("\n")]

    for col in cols:
        if " " in col:
            pattern = r'\b' + re.escape(col) + r'\b'
            sql = re.sub(pattern, f'"{col}"', sql)
    return sql


def generate_sql_query(question, schema):

    SYSTEM_PROMPT = f"""
You are an SQL generator. Follow these STRICT rules:

1. You MUST use ONLY the columns that actually exist in the schema below.
2. NEVER assume or guess values that the user didn't mention.
3. NEVER add filters unless the user explicitly requests them.
4. If the question is general (e.g., "How many titles...?"), 
   do NOT add ANY WHERE clause.
5. Do NOT infer information from the filename (e.g., amazon_prime_titles.csv).
6. SQL MUST reference this table name exactly: uploaded_table
7. ALWAYS keep queries simple: SELECT … FROM uploaded_table …
8. DO NOT guess genres, ratings, types, or dates.
9. If a column name is missing from the schema, respond with:
   "Column does not exist".
10. The SQL MUST NEVER hallucinate. If unsure, generate:
    "SELECT * FROM uploaded_table LIMIT 5;"
11. If the question asks specifically for "movies" or "tv shows", 
    then use a WHERE clause:
    - WHERE LOWER(type) = 'movie'
    - WHERE LOWER(type) = 'tv show'
12. When matching values (e.g., "Movie", "TV Show"), 
    ALWAYS lower-case both sides:
    WHERE LOWER(type) = LOWER('Movie')

Return ONLY valid SQLite SQL.

=== SCHEMA START ===
{schema}
=== SCHEMA END ===
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question}
        ],
        temperature=0.0
    )

    sql = response.choices[0].message.content.strip()

    sql = quote_columns(sql, schema)

    sql = sql.replace("```sql", "").replace("```", "").strip()

    return sql
