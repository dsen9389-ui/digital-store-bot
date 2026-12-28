Digital Store Bot

Manage digital inventory and sales seamlessly inside Telegram.

Features
- Manage digital inventory easily with instant updates
- Automated buyer checkout flow for seamless digital delivery
- Track customer orders and sales statistics in real time

Local Setup
1. Clone repository and navigate to folder
2. Create virtual environment: python -m venv venv
3. Activate virtual environment: source venv/bin/activate
4. Install dependencies: pip install -r requirements.txt
5. Copy .env.example to .env and insert your BOT_TOKEN
6. Run bot: python main.py

Cloud Deployment Guide for Render or Koyeb
1. Create a new Web Service or Background Worker on Render or Koyeb
2. Connect your GitHub repository
3. Set Build Command: pip install -r requirements.txt
4. Set Start Command: python main.py
5. Add environment variable BOT_TOKEN with your Telegram bot token
6. Deploy and monitor logs
