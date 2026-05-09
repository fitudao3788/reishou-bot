import os

import discord
import dotenv
from loguru import logger

intents = discord.Intents.default()
client = discord.Client(intents=intents)

tree = discord.app_commands.CommandTree(client)

@client.event
async def on_ready():
    logger.info(f"Logged in as {client.user}")

    await tree.sync()

@tree.command(name="reishou", description="冷笑します")
async def reishou(interaction: discord.Interaction):
    await interaction.response.send_message("うおw")

if __name__ == "__main__":
    dotenv.load_dotenv()

    client.run(os.environ.get("DISCORD_BOT_TOKEN") or "")
