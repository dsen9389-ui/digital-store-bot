Digital Store Bot

Overview
Digital Store Bot is a production-ready Telegram bot built with Python 3.11 and aiogram 3.x. It empowers sellers to manage inventory and provide instant delivery of digital goods directly inside Telegram.

Features
- Manage products and inventory easily
- Automated checkout and instant delivery of digital goods
- Persistent SQLite database storage

Local Setup
1. Clone repository
2. Create virtual environment and activate it
3. Install dependencies using pip install -r requirements.txt
4. Copy .env.example to .env and set your BOT_TOKEN
5. Run python main.py

Cloud Deployment Guide (Render or Koyeb)
1. Create a new Web Service or Background Worker on Render/Koyeb
2. Connect your repository
3. Set build command: pip install -r requirements.txt
4. Set start command: python main.py
5. Add environment variable BOT_TOKEN with your actual token
6. Deploy
