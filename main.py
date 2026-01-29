import telebot
bot = telebot.TeleBot("PASTE_YOUR_TOKEN_HERE",parse_mode="HTML")
def simple_calc(text: str)->float:
    op = []
    numbers = []
    i = 0
    current_numbers = ""
    for cur in text:
        if cur.isdigit() or cur == ".":
            current_numbers += cur
        if not (cur.isdigit() or cur=="."):
            numbers.append(float(current_numbers))
            current_numbers = ""
            op.append(cur)
    numbers.append(float(current_numbers))
    while i < len(op):
        if op[i] == "*":
            numbers[i] *= numbers[i + 1]
            del numbers[i + 1]
            del op[i]
        elif op[i] == "/":
            if numbers[i + 1] == 0:
                raise ZeroDivisionError("Нельзя делить на 0, гений")
            else:
                numbers[i] /= numbers[i + 1]
                del numbers[i + 1]
                del op[i]
        else:
            i += 1
    i = 0
    while i < len(op):
        if op[i] == "+":
            numbers[i] += numbers[i + 1]
            del numbers[i + 1]
            del op[i]
        elif op[i] == "-":
            numbers[i] -= numbers[i + 1]
            del numbers[i + 1]
            del op[i]
        else:
            i += 1
    result = numbers[0]
    return result
def evaluate(text: str)->float:
    text = text.replace(" ", "")
    while "(" in text:
        start= text.rfind("(")
        end= text.find(")",start)
        inner=text[start+1:end]
        result=simple_calc(inner)
        text=text[:start]+str(result)+text[end+1:]
    return simple_calc(text)
@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.reply_to(message,"Здравствуй, это калькулятор. Дай мне порешать")
@bot.message_handler(content_types=["text"])
def calculation(message):
    text = message.text
    result = evaluate(text)
    bot.reply_to(message,str(result))
bot.infinity_polling()