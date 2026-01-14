import discord
import requests
import json
import os
from dotenv import load_dotenv

def get_meme():
  response = requests.get('https://meme-api.com/gimme')
  json_data = json.loads(response.text)
  return json_data['url']

intents = discord.Intents.default()
intents.message_content = True

class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message):
        if message.author == self.user:
            return
        if message.content.startswith('!meme'):
            await message.channel.send(get_meme())

        if message.content.startswith('!hello'):
            await message.channel.send('Hello World!')

client = MyClient(intents=intents)

load_dotenv()

TOKEN = os.getenv('DISCORD_TOKEN')

if not TOKEN:
    print("Error: Token not found! Please set DISCORD_TOKEN environment variable or add it to .env file.")
    exit(1)

client.run(TOKEN)

