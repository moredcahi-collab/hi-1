
import discord
from discord.ext import commands
import os

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = 1403799138755149875
OWNER_ID = 1046796015564509255

intents = discord.Intents.default()
intents.messages = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot connected as {bot.user}")

@bot.command()
async def פתיחת_תיק(ctx, שם_שופט, סיבה, שם_נאשם, שם_תובע, הוכחות):
    if ctx.channel.id != CHANNEL_ID:
        return await ctx.send("לא ניתן לפתוח תיק כאן.")
    embed = discord.Embed(title="פתיחת תיק", color=0x00ff00)
    embed.add_field(name="שם השופט", value=שם_שופט, inline=False)
    embed.add_field(name="סיבה", value=סיבה, inline=False)
    embed.add_field(name="שם הנאשם", value=שם_נאשם, inline=False)
    embed.add_field(name="שם התובע", value=שם_תובע, inline=False)
    embed.add_field(name="הוכחות", value=הוכחות, inline=False)
    await ctx.send(embed=embed)

bot.run(TOKEN)
