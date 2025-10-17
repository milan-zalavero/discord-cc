import discord
from discord.ext import commands
import asyncio
import os

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = 1428524011696165014

CATEGORIES = {
    "GENERAL": {
        "channels": ["bienvenida", "anuncios", "reglas", "roles-y-niveles", "enlaces-importantes"]
    },
    "ENTRETENIMIENTO": {
        "channels": ["memes", "manga", "anime", "hentai", "p-dramas"]
    },
    "JUEGOS": {
        "channels": ["lol", "wuwa", "genshin", "zzz", "minecraft", "csgo"]
    }
}

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=">", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")

@bot.command(name="crear-canales")
@commands.has_permissions(administrator=True)
async def crear_canales(ctx):
    """Crea automáticamente todas las categorías y canales"""
    guild = ctx.guild
    
    try:
        for category_name, data in CATEGORIES.items():
            category = await guild.create_category(category_name)
            print(f"✓ Categoría '{category_name}' creada")
            
            for channel_name in data["channels"]:
                await category.create_text_channel(channel_name)
                print(f"  ✓ Canal '#{channel_name}' creado")
            
            await asyncio.sleep(0.5)
        
        await ctx.send("✅ ¡Todos los canales y categorías han sido creados exitosamente!")
    
    except Exception as e:
        await ctx.send(f"❌ Error al crear canales: {str(e)}")
        print(f"Error: {e}")

@bot.command(name="hola")
async def hola(ctx):
    """Responde a un saludo"""
    await ctx.reply("tu nariz contra mis bolas")

@bot.command(name="limpiar-canales")
@commands.has_permissions(administrator=True)
async def limpiar_canales(ctx):
    """Elimina todas las categorías y canales creados (CUIDADO)"""
    guild = ctx.guild
    
    try:
        for category_name in CATEGORIES.keys():
            category = discord.utils.get(guild.categories, name=category_name)
            if category:
                for channel in category.channels:
                    await channel.delete()
                await category.delete()
                print(f"✓ Categoría '{category_name}' eliminada")
        
        await ctx.send("✅ ¡Todas las categorías y canales han sido eliminados!")
    
    except Exception as e:
        await ctx.send(f"❌ Error al limpiar canales: {str(e)}")
        print(f"Error: {e}")

bot.run(TOKEN)