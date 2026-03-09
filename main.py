"""
Bot DM All uniquement
Préfixe : +
Anti-rate-limit : 3-6s entre chaque DM
"""
import discord
from discord.ext import commands
from config import TOKEN
from dmall.sender import send_dm_all

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True

bot = commands.Bot(command_prefix="+", intents=intents)


@bot.event
async def on_ready():
    print(f"Bot DM All connecte : {bot.user}")


@bot.command(name="dmall")
@commands.has_permissions(administrator=True)
@commands.cooldown(1, 600, commands.BucketType.guild)
async def dmall(ctx, *, message: str):
    """Envoie un DM a tous les membres (anti-rate-limit)"""
    members = [m for m in ctx.guild.members if not m.bot]
    if not members:
        await ctx.send("Aucun membre a contacter.")
        return

    embed = discord.Embed(
        title="Confirmation DM All",
        description=f"Envoyer a **{len(members)}** membres :\n\n{message[:400]}{'...' if len(message) > 400 else ''}",
        color=0x5865F2,
    )
    embed.add_field(name="Confirmation", value="Tape `CONFIRMER` pour valider, `annuler` pour annuler.", inline=False)
    embed.add_field(name="Anti-rate-limit", value="Delai 3-6 secondes entre chaque DM.", inline=False)
    embed.set_footer(text="Cooldown: 10 min")
    await ctx.send(embed=embed)

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        msg = await bot.wait_for("message", check=check, timeout=60)
    except Exception:
        await ctx.send("Timeout. Annule.")
        return

    if msg.content.strip().upper() != "CONFIRMER":
        await ctx.send("Annule.")
        return

    status_msg = await ctx.send("Envoi... (0/" + str(len(members)) + ")")

    async def on_progress(current, total, success, failed, extra):
        try:
            txt = f"Envoi... ({current}/{total}) OK {success} Echec {failed}"
            if extra:
                txt += f"\n{extra}"
            await status_msg.edit(content=txt)
        except Exception:
            pass

    success, failed = await send_dm_all(members, message, on_progress)

    embed = discord.Embed(
        title="DM All termine",
        description=f"**{success}** recus | **{failed}** echecs | Total: **{len(members)}**",
        color=0x57F287,
    )
    await status_msg.edit(content=None, embed=embed)


@dmall.error
async def dmall_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        await ctx.send(f"Cooldown : attendez {int(error.retry_after)}s.")
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send("Administrateur requis.")
    else:
        await ctx.send(f"Erreur : {error}")


if __name__ == "__main__":
    bot.run(TOKEN)
