<h1 align="center">Telegram Recipes Bot</h1>
<p align="center"><em>Find a dish, check the ingredients, and keep the recipe in your Telegram chat.</em></p>
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square" alt="Python 3.11">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-237A57?style=flat-square" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/build-no%20CI%20configured-64748B?style=flat-square" alt="Build status: no CI configured">
</p>

Browse **792 recipes across 14 categories** in English or Russian. Each dish has an ingredient list and cooking instructions, and your favorites follow you when you switch languages.

## Table of Contents

[Features](#features) · [Tech Stack](#stack) · [Quick Start](#setup) · [Project Structure](#structure) · [Demo](#demo) · [License](#licensing) · [Contact](#maintainer)

<a name="features"></a>

## ✨ Bot Features

Send `/start` to create your profile on the first visit or restart a conversation. Then open `/menu` to choose **Catalog**, **Search by name**, or **Favorites**. The Telegram command menu and `/help` show the commands available to your role.

### 📚 Find a dish

- **Browse by category.** Choose from 14 categories, including Breakfast, Pasta, Seafood, Vegan, and Dessert. Each page shows up to six numbered dishes, with arrows and a page counter.
- **Search by title.** Type any part of a dish name in the current language. Search ignores capitalization and shows the number of matches. If the list is empty, you can immediately try another name.
- **Keep your place.** Open a dish from any list and tap **Back** to return to the page you were browsing. This works for categories, search results, and favorites.

### 🍳 Cook from a recipe card

The card shows the dish, its category and cuisine, and the ingredients with their quantities. Tap **Cooking** to open the full preparation instructions. Tap **Back to ingredients** when you need to check an amount.

### ⭐ Build a personal cookbook

Tap **Add to favorites** on a recipe card. The bot confirms the save and keeps one entry per dish in your collection. Open **Favorites** from the main menu to browse saved dishes. To remove one, reopen its card and tap **Remove from favorites**.

### 🌍 Use the cookbook in two languages

On your first visit, the bot uses your Telegram language if it matches English or Russian. Russian is the fallback. Open `/lang` to preview a choice, then tap **Save** to apply it or **Cancel** to keep your preference. Menus, search, and recipe text use the selected language. A dish saved in English also appears in your Russian favorites under its translated title.

### 🛡️ Moderate access and review activity

Admins get three additional commands in their chat menu. The bot assigns the admin role at registration using `ADMIN_IDS`.

| Command | What it does |
| --- | --- |
| `/ban @username` or `/ban 123456789` | Silently blocks a registered user's messages and button actions. |
| `/unban @username` or `/unban 123456789` | Restores access. The bot reports if the account is unknown or already has the requested status. |
| `/statistics` | Shows up to five users, ranked by total recorded actions across all days, with their Telegram IDs and counts. |

The bot counts activity per user and day after handling an update successfully. It also records when a user blocks the bot and marks them active again when they return with `/start`.

<a name="stack"></a>

## 🛠 Tech Stack

| Technology | Role |
| --- | --- |
| Python 3.11 · aiogram 3 | Handles Telegram commands and inline buttons through asynchronous long polling. |
| PostgreSQL 17 · psycopg 3 | Stores user profiles, favorites, and daily activity counts. |
| Redis 7.4 | Tracks conversation state while a user enters a search or selects a language. |
| JSON catalogs | Supply localized recipes at startup for in-memory browsing and search. |
| Docker Compose · pgAdmin | Runs the bot and its backing services together and provides a database browser. |

<a name="setup"></a>

## 🚀 Quick Start

You need **Git**, **Docker with Compose**, and a Telegram bot token. Create a bot with the `/newbot` command in [@BotFather](https://t.me/BotFather).

### 1. Clone the repository

```bash
git clone https://github.com/fairshape/telegram-recipes_bot.git
cd telegram-recipes_bot
cp .env.example .env
```

### 2. Configure the environment

Edit `.env` before the first launch.

| Variable | Value |
| --- | --- |
| `BOT_TOKEN` | Replace the example value with the token from BotFather. |
| `ADMIN_IDS` | Enter comma-separated numeric Telegram IDs, or leave empty. The bot assigns roles on each user's first `/start`. |
| `POSTGRES_PASSWORD` and `REDIS_PASSWORD` | Set a password for each service. Keep the Compose hosts (`postgres`, `redis`) and ports (`5432`, `6379`). |
| `PGADMIN_DEFAULT_EMAIL` and `PGADMIN_DEFAULT_PASSWORD` | Set the sign-in details for pgAdmin. |

### 3. Build and launch

```bash
docker compose up -d --build
docker compose ps
docker compose logs -f bot
```

Docker installs the Python dependencies from `requirements.txt` during the build. Once PostgreSQL and Redis pass their health checks, the bot container creates its database tables and starts polling Telegram.

Open your bot, send `/start`, then `/menu`. Press `Ctrl+C` to exit the log view. To stop the stack, run `docker compose down`.

<a name="structure"></a>

## 📂 Project Structure

```text
telegram-recipes_bot/
├── app/
│   ├── bot/                      # Routers, keyboards, middleware, and chat states
│   ├── infrastructure/database/  # PostgreSQL connections and queries
│   └── services/services.py      # Title search, category grouping, and card formatting
├── config/config.py              # Environment settings
├── locales/
│   ├── en/                       # English interface strings and recipe catalog
│   └── ru/                       # Russian interface strings and recipe catalog
├── migrations/create_tables.py   # Users, favorites, and activity tables
├── .env.example                  # Configuration template
├── docker-compose.yml            # Bot, PostgreSQL, Redis, and pgAdmin
├── Dockerfile                    # Python runtime and dependencies
├── entrypoint.sh                 # Database setup and bot startup
├── main.py                       # Application entry point
└── requirements.txt              # Python dependencies
```

<a name="demo"></a>

## 📸 Screenshots / Demo

Try this in the English interface:

1. Send `/menu`, tap **Search by name**, and enter `carbonara`.
2. Open **Spaghetti alla Carbonara**. The card lists spaghetti, egg yolks, bacon, pecorino, salt, and black pepper.
3. Tap **Add to favorites**, then **Cooking** to read the instructions.
4. Send `/menu` and open **Favorites** to find the dish again.

<!-- Screenshot slot: English search results for “carbonara”. -->
<!-- Screenshot slot: Spaghetti alla Carbonara with its ingredient list and action buttons. -->

<a name="licensing"></a>

## 📄 License

The project code is released under the [MIT License](LICENSE).

<a name="maintainer"></a>

## 📬 Contact

Maintained by [@fairshape](https://github.com/fairshape). For questions or bug reports, visit the [project repository](https://github.com/fairshape/telegram-recipes_bot).
