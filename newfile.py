import os
from telethon import TelegramClient

# البيانات التي أرسلتها مدمجة هنا
api_id = 33610806
api_hash = '63e2b3362d13d49fcc8856a186cef236'

# اسم ملف الجلسة الذي يجب أن ترفعه مع هذا الكود
session_name = 'session_hicham1'

async def main():
    print("جاري الاتصال بـ تليجرام...")
    client = TelegramClient(session_name, api_id, api_hash)
    await client.start()
    print("تم الاتصال بنجاح!")
    
    # هنا سيعمل السكربت في الخلفية
    await client.run_until_disconnected()

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())
