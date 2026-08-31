# 🍽 Telegram Recipes Bot

A Telegram bot with a recipe catalog in Russian and English. Users can browse recipes by category, save favorites, and switch the interface language.

## Features

- 📖 A catalog of 790+ recipes with ingredients and step-by-step instructions
- 🌍 Full interface localization (Russian / English)
- ⭐ Favorites — unlimited recipes per user
- 📊 User activity tracking
- 🔐 Admin panel: ban/unban users, view statistics

## Bot commands

| Command | Description |
|---|---|
| `/start` | Restart the bot |
| `/menu` | Open the recipe catalog |
| `/lang` | Set the interface language |
| `/help` | View help |
| `/ban` | *(admin)* Ban a user |
| `/unban` | *(admin)* Unban a user |
| `/statistics` | *(admin)* View activity statistics |

## Stack

- **Python** + **[aiogram](https://docs.aiogram.dev/)** — asynchronous framework for the Telegram Bot API
- **PostgreSQL** + **[psycopg](https://www.psycopg.org/psycopg3/)** (async) — database
- JSON — storage for interface translations and recipe data

## Database structure

- **`users`** — user data (language, role, ban status)
- **`activity`** — daily user activity tracking
- **`favourites`** — users' favorite recipes (array of recipe `id`s, no limit)

## Installation and setup

```bash
# Clone the repository
git clone https://github.com/fairshape/telegram-recipes_bot.git
cd telegram-recipes_bot

# Set up environment variables
cp .env.example .env
# fill in BOT_TOKEN, ADMIN_IDS, and other parameters

# Start the bot
docker compose up -d --build
```

## Environment variables

To run the application, create a `.env` file in the project root and fill it in according to the following template:

| Variable | Type / Example | Description |
| :--- | :--- | :--- |
| **Logging** | | |
| `LOG_LEVEL` | `DEBUG` / `INFO` | Application logging level |
| `LOG_FORMAT` | `"[%(asctime)s] #%..."` | Log output format string |
| **Bot** | | |
| `BOT_TOKEN` | `123456:ABC...` | Telegram bot token from [@BotFather](https://t.me/BotFather) |
| `ADMIN_IDS` | `173901673` | Telegram IDs of bot administrators (comma-separated) |
| **PostgreSQL** | | |
| `POSTGRES_DB` | `postgres` | Database name |
| `POSTGRES_HOST` | `postgres` / `localhost` | Host for connecting to the DB (service name in Docker) |
| `POSTGRES_PORT` | `5432` | Port for connecting to PostgreSQL |
| `POSTGRES_USER` | `postgres` | Database username |
| `POSTGRES_PASSWORD` | `your_password` | Database user password |
| **PgAdmin** | | |
| `PGADMIN_DEFAULT_EMAIL` | `admin@example.com` | Email for logging into the PgAdmin panel |
| `PGADMIN_DEFAULT_PASSWORD`| `your_password` | Password for logging into the PgAdmin panel |
| `PGADMIN_PORT` | `5050` | External web port for the PgAdmin interface |
| **Redis** | | |
| `REDIS_DATABASE` | `1` | Redis database number in use (0-15) |
| `REDIS_HOST` | `redis` / `localhost` | Host for connecting to Redis (service name in Docker) |
| `REDIS_PORT` | `6379` | Port for connecting to Redis |
| `REDIS_USERNAME` | `default` | Redis username (**do not change!**) |
| `REDIS_PASSWORD` | `default` | Password for accessing Redis |

> ⚠️ **Important:** The `.env` file contains sensitive data and **must not** be committed to the Git repository. Make sure it's added to `.gitignore`. For collaborative work, only share the template structure (e.g., `.env.example`).

## Localization

Interface text and recipes are stored separately for each language:

```
locales/
├── ru/
│   ├── recipes_ru.json
│   └── translations_ru.py
└── en/
    ├── recipes_en.json
    └── translations_en.py
```

The user's language is detected automatically (based on the Telegram client language), with the option to switch manually via `/lang`.

## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This project is licensed under the terms of the MIT license.
