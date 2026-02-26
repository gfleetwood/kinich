import os, json, requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

def telegram_setup():
    
    print('starting...')
    token_tlg = os.environ['TELEGRAM_TOKEN']
    app = Application.builder().token(token_tlg).build()

    # Commands
    app.add_handler(CommandHandler('start', start_command))
    #app.add_handler(CommandHandler('help', help_command))

    # Custom
    #app.add_handler(CommandHandler('custom', custom_command))

    # Messages
    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    # Errors
    app.add_error_handler(error)

    print('polling...')
    app.run_polling(poll_interval = 5)

def telegram_send_message():

    url = f"https://api.telegram.org/bot7/sendMessage"
    headers = {'Content-Type': 'application/json'}
    data = {"chat_id": "6", "text": "hello"}
    response = requests.post(url, headers = headers, data = json.dumps(data))
    print(response.json())

    return True

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Hello. This is working.')

async def error(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f'Update {update} caused error {context.error}')

def handle_response(text):

    print('response: ', text)

    connection = pika.BlockingConnection(pika.ConnectionParameters(host = 'localhost'))
    channel = connection.channel()
    channel.queue_declare(queue = 'hello')
    channel.basic_publish(exchange = '', routing_key = 'hello', body = text)
    connection.close()

    return('got it')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    BOT_USERNAME = environ['BOT_USERNAME']

    # only accept messages from me or richard: 6455666695 & 
    print(update.message.from_user.id)

    message_type: str = update.message.chat.type
    text: str = update.message.text

    #print(f'User ({update.message.chat.id}) in {message_type}: "{text}"')

    if message_type == 'group':
        if BOT_USERNAME in text:
            new_text: str = text.replace(BOT_USERNAME, '').strip()
            response: str = handle_response(new_text)
        else:
            return
    else:
        response: str = handle_response(text)

    #print(f'Bot: {response}')
    await update.message.reply_text(response)