import os
import json
import discord
from discord.ext import commands, tasks
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TOKEN")
OWNER_ID = 1377676191514755093

intents = discord.Intents.default()

bot = commands.Bot(command_prefix="!", intents=intents)

channel_id = None
running = False
message = """🔥 Hello everyone!"""

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    synced = await bot.tree.sync()
    print(f"✅ Synced {len(synced)} slash commands.")

@tasks.loop(seconds=1)
async def auto_message():
    if running and channel_id:
        channel = bot.get_channel(channel_id)
        if channel:
            await channel.send(message)

def is_owner(interaction: discord.Interaction):
    print(f"User ID: {interaction.user.id}")
    print(f"Owner ID: {OWNER_ID}")
    return interaction.user.id == OWNER_ID

@bot.tree.command(name="ping", description="Check if the bot is online")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(
        f"🏓 Pong!\nYour ID: {interaction.user.id}",
        ephemeral=True
    )

@bot.tree.command(name="start", description="Start auto messages")
async def start(interaction: discord.Interaction):
    if interaction.user.id != OWNER_ID:
        await interaction.response.send_message(
            "🚫 Only the bot owner can use this command.",
            ephemeral=True
        )
        return

    global running, channel_id
    running = True
    channel_id = interaction.channel.id

    if not auto_message.is_running():
        auto_message.start()

    await interaction.response.send_message("✅ Auto messages started!")
@bot.tree.command(name="stop", description="Stop auto messages")
async def stop(interaction: discord.Interaction):
    if interaction.user.id != OWNER_ID:
        await interaction.response.send_message(
            "🚫 Only the bot owner can use this command.",
            ephemeral=True
        )
        return

    global running
    running = False

    await interaction.response.send_message("🛑 Auto messages stopped!")

@bot.tree.command(name="setmessage", description="Change the auto message")
@app_commands.describe(text="The message the bot will send")
async def setmessage(interaction: discord.Interaction, text: str):

    if interaction.user.id != OWNER_ID:
        await interaction.response.send_message(
            "🚫 Only the bot owner can use this command.",
            ephemeral=True
        )
        return

    global message
    message = text

    await interaction.response.send_message(
        "✅ Auto message updated!"
    )
bot.run(TOKEN)