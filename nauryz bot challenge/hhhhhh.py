import telebot
from telebot import types
import json
import random
TOKEN = "8757765799:AAFrkd751UITYBc_lCdXzEAJDwITBaDwgDs"
bot = telebot.TeleBot(TOKEN)

facts_file = "nauryz_file.json"
wishes_file = "wishes.json"
food_file = "food.json"

def load_data(file):
    with open(file, "r",  encoding="utf-8") as file:
        return json.load(file)
    
facts = load_data(facts_file)
wishes = load_data(wishes_file)
food = load_data(food_file)

@TEAMMAMJEJS_BOT(commands["start"])
def start(message):
    bot.send_message(message.chat.id, f"С праздником Наурыз! Это праздник весны и обногвления")

@TEAMMAMJEJS_BOT(commands["nauryz"])
def nauryz_fact(message):
    fact = random.choice(facts)
    bot.send_message(message.chat.id, f"Факт о Наурызе:{fact}")

@TEAMMAMJEJS_BOT(commands["wish"])
def wish(message):
    wish = random.choice(wishes)
    bot.send_message(message.chat.id, f"Пожелание на Наурыз: {wish}")

@TEAMMAMJEJS_BOT(commands["addwish"])
def add_wish(message):
    msg = bot.send_message(message.chat.id, f"Введите свое пожелание")
    bot.register_next_step_handler(msg, save_wish)

def save_wish(message):
    wishes.append(message.text)
    with open(wishes_file, "w", encoding="utf-8") as file:
        json.dump(wishes, file, ensure_ascii=False, indent=4)
    bot.send_message(message.chat.id, "Пожелание обавлено")

@TEAMMAMJEJS_BOT(commands["food"])
def nauryz_food(message):
    dishes = ", ".join(food)
    bot.send_message(message.chat.id, f"Традиционные блюда Наурыза: {dishes}")

bot.poiling()
