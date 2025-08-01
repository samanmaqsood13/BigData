from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

# Create bot
bot = ChatBot("MyBot")
trainer = ListTrainer(bot)

# Load training data
with open("Dialogs.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()

dialog_list = []
for line in lines:
    parts = line.split("\t")
    if len(parts) == 2:
        dialog_list.extend(parts)

# Train bot
trainer.train(dialog_list)

# Chat loop
print("🤖 Chatbot is ready! Type 'exit' to quit.")
while True:
    user = input("You: ")
    if user.lower() == "exit":
        print("Bot: Bye! 👋")
        break
    response = bot.get_response(user)
    print("Bot:", response)
