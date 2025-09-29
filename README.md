# Bank AI Yordamchisi

AI bilan bank ma'lumotlarini tahlil qilish dasturi.

## Nima kerak

```bash
pip install streamlit pandas openpyxl requests sqlite3
```

## AI modelni o'rnating

```bash
ollama pull qwen2.5:3b
```

## Ishlatish

1. Ma'lumotlar bazasini yarating:
```bash
python create_db.py
```

2. Dasturni ishga tushiring:
```bash
streamlit run ui.py
```

3. Brauzerda: http://localhost:8501

## Savol misollari

- "Viloyatlar bo'yicha mijozlarni sanab chiq"
- "Toshkent viloyatidagi mijozlar"
- "Eng yuqori balansli hisoblar"

## Muammo bo'lsa

- Ollama ishga tushiring: `ollama serve`
- Model borligini tekshiring: `ollama list`