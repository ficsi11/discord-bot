import discord
import os
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix=".", intents=intents)

# ======================
# READY
# ======================

@bot.event
async def on_ready():
    print(f"Bot logged in as {bot.user}")

# ======================
# ROLES
# ======================

VS_ROLE = "SB × Versus 🜲"
EA_ROLE = "SB × Exclusive Access 🜲"
SB_MEMBER_ROLE = "SB × Member 🜲"
SB_TEST_ROLE = "SB × Test 🜲"

# ======================
# VS COMMANDS
# ======================

@bot.command()
@commands.has_permissions(manage_roles=True)
async def vs(ctx, *members: discord.Member):
    role = discord.utils.get(ctx.guild.roles, name=VS_ROLE)
    if role is None:
        await ctx.send("VS role not found.")
        return

    for member in members:
        await member.add_roles(role)

    await ctx.send("VS role assigned successfully.")


@bot.command()
@commands.has_permissions(manage_roles=True)
async def vsr(ctx, *members: discord.Member):
    role = discord.utils.get(ctx.guild.roles, name=VS_ROLE)
    if role is None:
        await ctx.send("VS role not found.")
        return

    for member in members:
        if role in member.roles:
            await member.remove_roles(role)

    await ctx.send("VS role removed successfully.")


@bot.command()
@commands.has_permissions(manage_roles=True)
async def vsrall(ctx):
    role = discord.utils.get(ctx.guild.roles, name=VS_ROLE)
    if role is None:
        await ctx.send("VS role not found.")
        return

    count = 0
    for member in role.members:
        await member.remove_roles(role)
        count += 1

    await ctx.send(f"VS role removed from {count} members.")

# ======================
# EA COMMANDS
# ======================

@bot.command()
@commands.has_permissions(manage_roles=True)
async def ea(ctx, *members: discord.Member):
    role = discord.utils.get(ctx.guild.roles, name=EA_ROLE)
    if role is None:
        await ctx.send("EA role not found.")
        return

    for member in members:
        await member.add_roles(role)

    await ctx.send("EA role assigned successfully.")


@bot.command()
@commands.has_permissions(manage_roles=True)
async def ear(ctx, *members: discord.Member):
    role = discord.utils.get(ctx.guild.roles, name=EA_ROLE)
    if role is None:
        await ctx.send("EA role not found.")
        return

    for member in members:
        if role in member.roles:
            await member.remove_roles(role)

    await ctx.send("EA role removed successfully.")

# ======================
# NICKNAME
# ======================

@bot.command()
@commands.has_permissions(manage_nicknames=True)
async def nick(ctx, member: discord.Member, *, name):
    role_ea = discord.utils.get(ctx.guild.roles, name=EA_ROLE)
    role_sb_member = discord.utils.get(ctx.guild.roles, name=SB_MEMBER_ROLE)
    role_sb_test = discord.utils.get(ctx.guild.roles, name=SB_TEST_ROLE)

    if role_ea in member.roles:
        final_nick = f"𝗘𝗔 • {name}"

    elif role_sb_member in member.roles or role_sb_test in member.roles:
        final_nick = f"𝗦𝗕 • {name} 愛"

    else:
        await ctx.send("The user does not have a valid role for nickname assignment.")
        return

    try:
        await member.edit(nick=final_nick)
        await ctx.send(f"Nickname changed to {final_nick}")
    except discord.Forbidden:
        await ctx.send("I do not have permission to change this user's nickname.")

# ======================
# START BOT
# ======================

bot.run(os.getenv("DISCORD_TOKEN"))
