import discord

# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()
# Activar el privilegio de lectura de mensajes
intents.message_content = True
# Crear un bot en la variable cliente y transferirle los privilegios
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Hemos iniciado sesión como {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('hola'):
        await message.channel.send("Hi!")
    elif message.content.startswith('hola como estas?'):
        await message.channel.send("hola muy bien \U0001f642")
    elif message.content.startswith('adios!'):
        await message.channel.send("adios que te vaya bien!")
    elif message.content.startswith('¿cual es la persona con mas dinero?'):
        await message.channel.send("es Elon Musk")
    elif message.content.startswith('¿cual es la persona mas inteligente?'):
        await message.channel.send("en la actualidad es terence tao")
    else:
        await message.channel.send(message.content)
