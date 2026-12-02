# AI KELAJAK HUB Telegram bot – MVP

Bu paket Payariq tumanida boshlanadigan AI KELAJAK HUB loyihasi uchun boshlang‘ich Telegram botdir.

## Bot nimalar qiladi?
- /start orqali salomlashadi
- AI xizmatlari va tariflarni ko‘rsatadi
- Buyurtma/murojaat matnini qabul qiladi
- `ADMIN_CHAT_ID` sozlangan bo‘lsa, murojaatni administratorga yuboradi
- Operator username'ini ko‘rsatishi mumkin

**Muhim:** Bu birinchi MVP. Hozircha tashqi AI API ulanmagan; “AI xizmatlari” bo‘limi xizmatlar katalogi vazifasini bajaradi. Keyingi bosqichda biznes ma’lumotlariga asoslangan AI javob moduli qo‘shiladi.

## 1. Telegram bot ochish
1. Telegram ichida rasmiy `@BotFather` akkauntini oching.
2. `/newbot` buyrug‘ini yuboring.
3. Bot nomi va username tanlang.
4. BotFather bergan tokenni hech kimga yubormang.

## 2. Kompyuterda ishga tushirish
Python 3.10 yoki yangiroq versiya kerak.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Kutubxonalarni o‘rnating:
```bash
pip install -r requirements.txt
```

`.env.example` faylidan nusxa olib `.env` deb nomlang va `BOT_TOKEN` qatoriga BotFather tokenini kiriting.

Windows PowerShell:
```powershell
Copy-Item .env.example .env
```

Botni ishga tushiring:
```bash
python bot.py
```

## 3. Administrator xabarnomasi (ixtiyoriy)
- Botni ishga tushiring va botga `/start` yuboring.
- O‘zingizning Telegram chat ID'ingizni ishonchli usulda aniqlang.
- `.env` ichidagi `ADMIN_CHAT_ID` ga kiriting.
- Botni qayta ishga tushiring.

## 4. O‘zgartirish
`.env` ichida:
- `BUSINESS_NAME` – loyiha nomi
- `CONTACT_USERNAME` – operator username'i (`@` belgisiz)
- `ADMIN_CHAT_ID` – buyurtmalar yuboriladigan chat ID

## Xavfsizlik va maxfiylik
- Bot tokenini chatga, ommaviy kanalga yoki GitHub'ga joylamang.
- Foydalanuvchilardan parol, bank karta ma’lumoti yoki ortiqcha shaxsiy ma’lumot so‘ramang.
- Buyurtma matni administratorga yuborilishini foydalanuvchiga ochiq bildiring.
- Ishga tushirishdan oldin maxfiylik xabari va ma’lumotlarni saqlash tartibini belgilang.
- Botni doimiy ishlatish uchun ishonchli hosting/VPS kerak bo‘ladi.

## Cheklov
Bu paket botni yaratish uchun manba kod beradi, lekin BotFather tokeni yo‘qligi sababli bot Telegram serverida avtomatik ro‘yxatdan o‘tkazilmagan yoki 24/7 joylashtirilmagan.
