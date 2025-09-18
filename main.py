import discord
from discord import app_commands
import os

# Definiere die Intents.
intents = discord.Intents.default()

# Erstelle die Bot-Instanz.
# `command_prefix` ist für Legacy-Befehle, aber mit Slash Commands nicht mehr zwingend nötig.
# Wir übergeben `intents` an den Bot.
bot = discord.Client(intents=intents)
tree = app_commands.CommandTree(bot)

# Slash Commands
@tree.command(name="hallo", description="Sagt Hallo zurück!")
async def hallo_command(interaction: discord.Interaction):
    await interaction.response.send_message("Hallo, ich bin dein Bot!")

@tree.command(name="kevin", description="Sagt etwas über Kevin aus")
async def kevin_command(interaction: discord.Interaction):
    await interaction.response.send_message("Kevin spielt gerne Fußball ⚽")




# User Context Menu Commands
@tree.context_menu(name="User Info")
async def user_info_command(interaction: discord.Interaction, member: discord.Member):
    # Erstellt eine Embed-Nachricht mit Benutzerinformationen
    embed = discord.Embed(title=f"User Info für {member.name}", color=discord.Color.blue())
    embed.add_field(name="Name", value=member.name, inline=True)
    embed.add_field(name="ID", value=member.id, inline=True)
    embed.add_field(name="Beigetreten am", value=member.joined_at.strftime("%Y-%m-%d") if member.joined_at else "Unbekannt", inline=False)

    await interaction.response.send_message(embed=embed, ephemeral=True) # `ephemeral=True` bedeutet, nur der Benutzer sieht die Nachricht.

@tree.context_menu(name="kevin")
async def kevin_context_command(interaction: discord.Interaction, member: discord.Member):
    await interaction.response.send_message("Kevin spielt gerne Fußball ⚽")



# Event: Der Bot ist bereit
@bot.event
async def on_ready():
    await tree.sync()  # Synchronisiert die Commands mit Discord
    print(f'Eingeloggt als {bot.user}')

# Startet den Bot mit dem Token aus der .env-Datei
token = os.getenv("TOKEN")
if not token:
    raise ValueError("TOKEN environment variable ist nicht gesetzt!")
bot.run(token)