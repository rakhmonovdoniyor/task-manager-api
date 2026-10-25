# Task Manager API

FastAPI, SQLAlchemy va SQLite asosida qurilgan oddiy REST API (vazifalar menejeri).

## Imkoniyatlar
- JWT autentifikatsiya: ro'yxatdan o'tish, login, token (30 daqiqa amal qiladi)
- Parollar bcrypt bilan hash qilinadi, ochiq saqlanmaydi
- Har foydalanuvchi faqat o'z vazifalarini ko'radi va o'zgartiradi
- Vazifa yaratish, ko'rish, qisman yangilash (PATCH), o'chirish
- Pydantic orqali kiruvchi ma'lumotlarni tekshirish (422 xatolar)
- Filtrlash (`?completed=true`) va sahifalash (`skip`, `limit`)
- Pytest bilan testlar (alohida in-memory baza)
- Avtomatik Swagger hujjat: `/docs`

## Ishga tushirish
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Brauzerda oching: http://127.0.0.1:8000/docs

## Testlar
```bash
pytest -v
```

## Endpointlar
| Metod | URL | Vazifasi |
|---|---|---|
| POST | /register | Ro'yxatdan o'tish |
| POST | /login | Login, token olish |
| POST | /tasks | Yangi vazifa (token kerak) |
| GET | /tasks | Ro'yxat (filtr, sahifalash) |
| GET | /tasks/{id} | Bitta vazifa |
| PATCH | /tasks/{id} | Qisman yangilash |
| DELETE | /tasks/{id} | O'chirish |

## Tuzilma
```
app/
  main.py      # endpointlar
  models.py    # SQLAlchemy modellari
  schemas.py   # Pydantic sxemalari
  auth.py      # parol hash, JWT yaratish va tekshirish
  database.py  # ulanish va sessiya
tests/
  test_tasks.py
```

## Keyingi qadamlar
Alembic migratsiyalari, refresh token, Docker, PostgreSQL.

## Eslatma
`SECRET_KEY` ni muhit o'zgaruvchisi orqali bering (`app/auth.py` da standart qiymat faqat ishlab chiqish uchun).
