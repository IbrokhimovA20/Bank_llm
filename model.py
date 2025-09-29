import requests

def generate_sql(question):
    """Make SQL from question"""
    
    prompt = f"""You are a SQL generator for SQLite banking database.

Tables:
- clients (id, name, birth_date, region)
- accounts (id, client_id, balance, open_date) 
- transactions (id, account_id, amount, date, type)

Regions: Toshkent, Samarqand, Buxoro, Fargona, Namangan, Andijon, Xorazm, Sirdaryo

Examples:
"Viloyatlar bo'yicha mijozlarni sanab chiq" -> SELECT region, COUNT(*) FROM clients GROUP BY region
"Toshkent viloyatidagi mijozlar" -> SELECT * FROM clients WHERE region = 'Toshkent'
"2024 yil iyun oyida Toshkent viloyati bo'yicha jami tranzaksiyalar summasini ko'rsat" -> SELECT SUM(t.amount) AS total_amount FROM transactions t JOIN accounts a ON t.account_id = a.id JOIN clients c ON a.client_id = c.id WHERE c.region = 'Toshkent' AND t.date >= '2024-06-01' AND t.date <= '2024-06-30'

Use SQLite syntax. For dates use BETWEEN or >= <= with 'YYYY-MM-DD' format.

Question: {question}
SQL:"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "qwen2.5:3b",
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )
        
        result = response.json()["response"]
        
        # Clean SQL
        if '```' in result:
            result = result.split('```')[1].strip()
            if result.startswith('sql'):
                result = result[3:].strip()
        
        return result.strip()
        
    except:
        return "-- Error"