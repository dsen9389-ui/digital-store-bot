# Digital Store Bot

A production-ready Telegram bot for selling digital products directly in chats. No external databases required.

## Features

- Manage inventory with built-in SQLite storage
- Process automatic customer purchases with instant delivery
- Deliver secure download links via Telegram file IDs

## Local Setup

1. Clone the repository
2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and set your `BOT_TOKEN`
5. Run the bot:
   ```
   python main.py
   ```

## Cloud Deployment (100% Free)

### Render

1. Push your code to GitHub
2. Go to Render.com and create a new Web Service
3. Set the build command to `pip install -r requirements.txt`
4. Set the start command to `python main.py`
5. Add your `BOT_TOKEN` as an environment variable
6. Deploy

### Koyeb

1. Push your code to GitHub
2. Go to Koyeb.com and create a new service
3. Set the build command to `pip install -r requirements.txt`
4. Set the start command to `python main.py`
5. Add your `BOT_TOKEN` as an environment variable
6. Deploy

## Usage

- `/start` - Get started with the bot
- `/help` - View help information
- `/status` - View store statistics
- Browse Products - View available digital items
- My Purchases - Access your purchased files
- Add Product (Seller) - Upload and list a new product