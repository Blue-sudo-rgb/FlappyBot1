import discord
from discord.ext import commands
from discord import app_commands

# ✅ Intents completos, incluindo leitura de mensagens
intents = discord.Intents.all()

# Prefixo + e bot
bot = commands.Bot(command_prefix="+", intents=intents)

# Quando o bot ligar
@bot.event
async def on_ready():
    print(f"O Bot {bot.user} está ligado!")

# Comando de prefixo
@bot.command()
async def ola(ctx):
    await ctx.send(f"Olá {ctx.author.mention}! Eu sou o Flappy.")

# Slash command
@bot.tree.command(name="ping", description="Responde Pong!")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong!")

# Sincroniza comandos
@bot.event
async def on_connect():
    await bot.tree.sync()

# Coloque o token do seu bot aqui
bot.run("MTQ4MjE2NTAyNTQ1MDc1ODE3NA.G2Hs3g.-16xAdIWGxE5gq0kQsp-PCDXEvRXn5ujEQbP4Q")