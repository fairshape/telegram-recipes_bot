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
- **Redis** + **[redis-py](https://readthedocs.io)** (async) — in-memory data store for caching, session management, and rate limiting
- JSON — storage for interface translations and recipe data- **Python** + **[aiogram](https://docs.aiogram.dev/)** — asynchronous framework for the Telegram Bot API

## Project structure

```
telegram-recipes_bot/
├── app/
│   ├── bot/
│   │   ├── enums/
│   │   │   └── roles.py               # User roles (admin/user)
│   │   ├── filters/
│   │   │   └── filters.py             # Custom handler filters
│   │   ├── handlers/
│   │   │   ├── admin.py               # Admin commands (ban, statistics)
│   │   │   ├── others.py              # Miscellaneous handlers
│   │   │   ├── settings.py            # Settings (language switch, etc.)
│   │   │   └── user.py                # User commands (menu, recipes)
│   │   ├── i18n/
│   │   │   ├── translator.py          # Interface localization
│   │   │   └── translator_recipes.py  # Recipe localization
│   │   ├── keyboards/
│   │   │   ├── callback_factory/
│   │   │   │   └── callback_data.py   # Callback data for inline buttons
│   │   │   ├── categories.py          # Recipe categories keyboard
│   │   │   ├── keyboards.py           # Shared keyboards
│   │   │   ├── menu_button.py         # Menu button
│   │   │   ├── menu_kb.py             # Main menu keyboard
│   │   │   ├── recipe_kb.py           # Recipe card keyboard
│   │   │   └── recipes_list.py        # Recipe list keyboard
│   │   ├── middlewares/
│   │   │   ├── database.py            # Database access middleware
│   │   │   └── user_pipeline.py       # User processing middleware
│   │   ├── states/
│   │   │   └── states.py              # FSM states
│   │   └── bot.py                     # Bot initialization and startup
│   ├── infrastructure/
│   │   └── database/
│   │       ├── connection.py          # PostgreSQL connection
│   │       └── db.py                  # Database queries
│   └── services/
│       └── services.py                # Application business logic
├── config/
│   └── config.py                      # Load configuration from .env
├── locales/
│   ├── en/
│   │   ├── recipes_en.json            # Recipes in English
│   │   └── txt.py                     # Interface text in English
│   └── ru/
│       ├── recipes_ru.json            # Recipes in Russian
│       └── txt.py                     # Interface text in Russian
├── migrations/
│   └── create_tables.py               # Database table creation
├── .env.example                       # Environment variables template
├── .gitignore
├── docker-compose.yml                 # Docker Compose configuration
├── Dockerfile                         # Application image
├── entrypoint.sh                      # Container entrypoint script
├── main.py                            # Application entry point
├── requirements.txt                   # Python dependencies
└── README.md
```

## Database structure

- **`users`** — user data (language, role, ban status)
- **`activity`** — daily user activity tracking
- **`favourites`** — users' favorite recipes (array of recipe `id`s, no limit)

## Prerequisites

Before running the project, make sure you have the following installed:

- **[Docker](https://docs.docker.com/get-docker/)** (20.10+) and **[Docker Compose](https://docs.docker.com/compose/install/)** (v2+) — the bot, PostgreSQL, pgAdmin, and Redis all run as containers, so no local Python or database setup is required
- **[Git](https://git-scm.com/downloads)** — to clone the repository
- **A Telegram Bot Token** — create one via [@BotFather](https://t.me/BotFather)
- **Your Telegram user ID** — needed to set `ADMIN_IDS` for admin access; you can get it from [@userinfobot](https://t.me/userinfobot)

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
