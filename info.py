# ==========================================
# TELEGRAM ADVANCED AUTO FILTER BOT
# DEVELOPER: DIPAN ROY
# ==========================================

import os
from os import environ

# ==========================================
# TELEGRAM CONFIGURATION
# ==========================================

API_ID = int(environ.get("API_ID", "37582819"))
API_HASH = environ.get("API_HASH", "0bb937560059a3dfe5ed743da153774d")
BOT_TOKEN = environ.get("BOT_TOKEN", "9272814545:AAEpP-rZD7WkP6wNX84MDqIRLEoq2995sfw")

# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DATABASE_URI = environ.get("DATABASE_URI", "mongodb+srv://dipankuri8j:dipankuri8j@cluster0.7oyjtke.mongodb.net/")
DATABASE_NAME = environ.get("DATABASE_NAME", "dipankuri8j")

# ==========================================
# ADMIN CONFIGURATION
# =========================================
ADMINS = [
    int(x)
    for x in environ.get("ADMINS", "7311138855").replace(",", " ").split()
    if x.strip().lstrip("-").isdigit()
]

# ==========================================
# CHANNEL CONFIGURATION
# ==========================================

BIN_CHANNEL = int(environ.get("BIN_CHANNEL", "-1005640668099"))

# ==========================================
# AUTO FILTER SETTINGS
# ==========================================

AUTO_FFILTER = environ.get(
    "AUTO_FFILTER", "True"
).lower() == "true"

SPELL_CHECK_REPLY = environ.get(
    "SPELL_CHECK_REPLY", "True"
).lower() == "true"

# ==========================================
# BOT SETTINGS
# ==========================================

PORT = int(environ.get("PORT", "8080"))

# ==========================================
# CONFIGURATION VALIDATION
# ==========================================

if API_ID == 0:
    raise ValueError("API_ID is missing in Render Environment!")

if not API_HASH:
    raise ValueError("API_HASH is missing!")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is missing!")

if not DATABASE_URI:
    raise ValueError("DATABASE_URI is missing!")

print("================================")
print("DIPAN ROY BOT CONFIGURATION")
print("Configuration loaded successfully!")
print("================================")
