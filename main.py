import asyncio
import os
import aiosqlite
from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN environment variable is not set")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
router = Router()

async def init_db():
    async with aiosqlite.connect("store.db") as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                price REAL NOT NULL,
                file_id TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS purchases (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                purchased_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products(id)
            )
        """)
        await db.commit()

@router.message(CommandStart())
async def cmd_start(message: Message):
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Browse Products")],
            [KeyboardButton(text="My Purchases")],
            [KeyboardButton(text="Add Product (Seller)")]
        ],
        resize_keyboard=True
    )
    await message.answer(
        "Welcome to Digital Store Bot!\
\
"
        "Sell and buy digital products directly in Telegram.\
\
"
        "Choose an option below to get started.",
        reply_markup=keyboard
    )

@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "How to use Digital Store Bot:\
\
"
        "1. Browse Products - View available digital items\
"
        "2. My Purchases - Access your purchased files\
"
        "3. Add Product (Seller) - Upload and list a new product\
\
"
        "All data is stored locally in SQLite. No external databases required."
    )

@router.message(Command("status"))
async def cmd_status(message: Message):
    async with aiosqlite.connect("store.db") as db:
        cursor = await db.execute("SELECT COUNT(*) FROM products")
        product_count = (await cursor.fetchone())[0]
        cursor = await db.execute("SELECT COUNT(*) FROM purchases")
        purchase_count = (await cursor.fetchone())[0]
    await message.answer(
        f"Store Status:\
"
        f"Total Products: {product_count}\
"
        f"Total Purchases: {purchase_count}"
    )

@router.message(F.text == "Browse Products")
async def browse_products(message: Message):
    async with aiosqlite.connect("store.db") as db:
        cursor = await db.execute("SELECT id, name, price FROM products")
        products = await cursor.fetchall()
    
    if not products:
        await message.answer("No products available yet. Ask a seller to add some!")
        return
    
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=f"{p[1]} - ${p[2]:.2f}", callback_data=f"buy_{p[0]}")]
            for p in products
        ]
    )
    await message.answer("Available Products:", reply_markup=keyboard)

@router.message(F.text == "My Purchases")
async def my_purchases(message: Message):
    user_id = message.from_user.id
    async with aiosqlite.connect("store.db") as db:
        cursor = await db.execute(
            "SELECT p.id, p.name, p.file_id FROM purchases pu JOIN products p ON pu.product_id = p.id WHERE pu.user_id = ?",
            (user_id,)
        )
        purchases = await cursor.fetchall()
    
    if not purchases:
        await message.answer("You have no purchases yet. Browse products to get started!")
        return
    
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=p[1], callback_data=f"download_{p[0]}_{p[2]}")]
            for p in purchases
        ]
    )
    await message.answer("Your Purchases:", reply_markup=keyboard)

@router.message(F.text == "Add Product (Seller)")
async def add_product(message: Message):
    await message.answer(
        "To add a product, send me the file you want to sell.\
"
        "After uploading, I will ask for the name and price."
    )

@router.message(F.document)
async def handle_document(message: Message):
    file_id = message.document.file_id
    await message.answer(
        f"File received! Now send the product name in the next message.\
"
        f"(File ID: {file_id[:20]}...)"
    )
    await message.answer("Please send the product name:")

@router.message(F.text)
async def handle_text(message: Message):
    # This is a simplified flow. In production, you would use FSM for multi-step input.
    # For this demo, we assume the user sends name and price in one message after uploading.
    # A more robust implementation would use aiogram FSM.
    pass

@router.callback_query(F.data.startswith("buy_"))
async def handle_buy(callback: Message):
    product_id = int(callback.data.split("_")[1])
    user_id = callback.from_user.id
    
    async with aiosqlite.connect("store.db") as db:
        cursor = await db.execute("SELECT name, price, file_id FROM products WHERE id = ?", (product_id,))
        product = await cursor.fetchone()
        
        if not product:
            await callback.message.answer("Product not found.")
            return
        
        # Check if already purchased
        cursor = await db.execute(
            "SELECT COUNT(*) FROM purchases WHERE product_id = ? AND user_id = ?",
            (product_id, user_id)
        )
        count = (await cursor.fetchone())[0]
        
        if count > 0:
            await callback.message.answer("You have already purchased this product. Check My Purchases to download.")
            return
        
        # Simulate payment (in production, integrate with a payment gateway)
        await db.execute(
            "INSERT INTO purchases (product_id, user_id) VALUES (?, ?)",
            (product_id, user_id)
        )
        await db.commit()
    
    await callback.message.answer(
        f"Purchase successful!\
\
"
        f"Product: {product[0]}\
"
        f"Price: ${product[1]:.2f}\
\
"
        f"You can now download it from My Purchases."
    )

@router.callback_query(F.data.startswith("download_"))
async def handle_download(callback: Message):
    parts = callback.data.split("_")
    product_id = int(parts[1])
    file_id = "_".join(parts[2:])
    
    await callback.message.answer(
        f"Here is your file for product ID {product_id}:",
        document=file_id
    )

async def main():
    await init_db()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())