import requests
import discord
from discord.ext import commands
import os, random, requests

# la variabile intents contiene i permessi al bot
intents = discord.Intents.default()
# abilita il permesso a leggere i contenuti dei messaggi
intents.message_content = True
# crea un bot e passa gli indents
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'Abbiamo fatto l\'accesso come {bot.user}')

@bot.command()
async def ciao(ctx):
    await ctx.send("Ciao!")

@bot.command()
async def password(ctx, lunghezza: int = 8):
    await ctx.send("Sto generando la password...")
    if lunghezza < 8 or lunghezza > 32:
        await ctx.send("la lunghezza minima è 8 e la lunghezza massima è 32")
    else:
        password = gen_pass(lunghezza)
        await ctx.send(f"La tua password è: {password}")

@bot.command()
async def meme(ctx):
    images = os.listdir("images")
    random_image = random.choice(images)
    with open("images/"+random_image, "rb") as f:
        picture = discord.File(f)
    
    await ctx.send(file=picture)

def routine():
    routine["Fai la raccolta differenziata", "Non sprecare acqua", "Spegni la luce quando non serve", "Utilizza i mezzi pubblicii"]

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

def lunedi():
    obbiettivo=input["Cosa devi fare il lunedi?"]
    if obbiettivo==lunedi:
        print(lunedi)
    else:
        print("Ricordati la prossima volta")

def get_dog_image_url():
    url = "https://random.dog/woof.json"
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command('duck')
async def duck(ctx):
    '''Una volta chiamato il comando duck, il programma richiama la funzione get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command('dog')
async def dog(ctx):
    
    image_url = get_dog_image_url()
    await ctx.send(image_url)




bot.run("MTQyMjI4NTAxMjk3NTM1Nzk2NA.G9Cg8e.GkO6q7yY0YrHTCKjLfenfpSr2pOxR-6yaO_oLw")