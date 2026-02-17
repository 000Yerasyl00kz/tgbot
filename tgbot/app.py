# from telethon import TelegramClient

# api_id = 30019814
# api_hash = "9503f264c97da9327a14a38fb77062fa"

# with TelegramClient("session", api_id, api_hash) as client:
#     dialogs = client.get_dialogs()

#     for dialog in dialogs:
#         print(dialog.name, dialog.id)

#     group_id = -1003384836933  # твой ID из web ссылки
#     group = client.get_entity(group_id)

#     participants = client.get_participants(group)

#     for user in participants:
#         if user.username:
#             print(user.username)


import asyncio
from telethon import TelegramClient

api_id = 30019814
api_hash = "9503f264c97da9327a14a38fb77062fa"

async def main():
    async with TelegramClient("session", api_id, api_hash) as client:
        
        dialogs = await client.get_dialogs()

        for dialog in dialogs:
            print(dialog.name, dialog.id)

        group_id = -1003384836933
        group = await client.get_entity(group_id)

        participants = await client.get_participants(group)

        for user in participants:
            if user.username:
                print(user.username)

asyncio.run(main())
