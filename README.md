Digital Store Bot

Overview
Sell digital products directly inside Telegram with automated checkout and order tracking.

Features
- Manage product inventory easily
- Process automated buyer payments
- Track customer order history

Local Setup
1. Clone the repository.
2. Create a virtual environment and activate it.
3. Install dependencies using pip install -r requirements.txt.
4. Copy .env.example to .env and insert your Telegram bot token.
5. Run python main.py.

Cloud Deployment Guide
You can deploy this bot on Render or Koyeb completely free of charge.
1. Push your code to a GitHub repository.
2. Create a new Web Service or Background Worker on Render / Koyeb.
3. Set the build command to pip install -r requirements.txt.
4. Set the start command to python main.py.
5. Add your BOT_TOKEN environment variable in the dashboard.
