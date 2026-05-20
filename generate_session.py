from telethon import TelegramClient

# بياناتك
api_id = 33610806
api_hash = '63e2b3362d13d49fcc8856a186cef236'
session_name = 'session_hicham1'

async def main():
    client = TelegramClient(session_name, api_id, api_hash)
    print("جاري محاولة تسجيل الدخول...")
    await client.start()
    print(f"تم إنشاء ملف الجلسة بنجاح باسم: {session_name}.session")
    print("الآن يمكنك إغلاق السكربت ورفع الملف الناتج إلى GitHub.")

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())
