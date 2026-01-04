import time
import asyncio
from telethon import TelegramClient

api_id = input("API ID: ")
api_hash = input("API Hash: ")
interval = float(input("Xabar jo'natish vaqt oralig'i (sekuntlarda): "))


client = TelegramClient('session_name', api_id, api_hash)

async def send_message_to_groups_and_channels():
    saved_messages = await client.get_entity('me')
    async for message in client.iter_messages(saved_messages, limit=1):
        last_message = message

        if last_message.text or last_message.media:
            async for dialog in client.iter_dialogs():
                if dialog.is_group or dialog.is_channel:  # Guruhlar va kanallar uchun
                    try:
                        if last_message.text:
                            await client.send_message(dialog.id, last_message.text)
                        elif last_message.media:
                            caption = last_message.text if last_message.text else ''
                            await client.send_file(dialog.id, last_message.media, caption=caption)

                        print(f"Xabar: {dialog.name} guruh/kanalga jo'natildi")
                    except Exception as e:
                        print(f"{dialog.name} guruh/kanalga xabar jo'natishda xatolik yuz berdi: {e}")

async def main():
    await client.start()
    while True:
        await send_message_to_groups_and_channels()
        print(f"Keyingi xabar {interval} sekunddan keyin jo'natiladi...")
        time.sleep(interval)

if __name__ == '__main__':
    asyncio.run(main())
