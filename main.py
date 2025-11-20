import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import random

# GIFs
HEADS_GIF = "https://tenor.com/view/coin-flip-coin-flip-heads-coin-gif-11367279720157303147"
TAILS_GIF = "https://tenor.com/view/coins-tails-coin-flip-a-coin-coinflip-gif-21479856"

HELLO_TRIGGERS = [
    "hello",
    "hi",
    "hey",
    "yo",
    "sup",
    "hlo",
    "helo",
    "hiya",
    "wassup",
    "whats up",
    "what's up",
    "helloo",
    "hellooo",
]

load_dotenv()
token = os.getenv("DISCORD_TOKEN")


intents = discord.Intents.default()
intents.message_content = True


bot = commands.Bot(command_prefix="!", intents=intents)

logging.basicConfig(level=logging.INFO)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash commands")
    except Exception as e:
        print(f"Sync error: {e}")


@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if any(word in message.content.lower() for word in HELLO_TRIGGERS):
        gif_url = "https://media.tenor.com/RhuGPzkzMTQAAAAC/basketball-meme.gif"
        await message.channel.send(gif_url)

    await bot.process_commands(message)


@bot.tree.command(name="coinflip", description="Flip a coin with an animation")
async def coinflip(interaction: discord.Interaction):
    result = random.choice(["Heads", "Tails"])
    gif_url = HEADS_GIF if result == "Heads" else TAILS_GIF

    embed = discord.Embed(
        title=f"The coin landed on **{result}**!",
        color=discord.Color.gold()
    )
    embed.set_image(url=gif_url)

    await interaction.response.send_message(embed=embed)

bot.run(token)


#https://discord.com/oauth2/authorize?client_id=1440726238590271488&scope=bot%20applications.commands&permissions=8  the url 