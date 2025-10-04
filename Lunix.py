import requests
import google.generativeai as genai
import openai
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from api_tokens import *


# GEMINI
genai.configure(api_key=strTokenGemini)
modGemini = genai.GenerativeModel('gemini-1.5-flash')

def perguntarGEMINI(prompt: str) -> str:
    try:
        resp = modGemini.generate_content(prompt)
        return resp.text.strip()
    except Exception as e:
        return f"❌ Erro Gemini: {e}"

# OPENAI
clienteOpenAI = openai.OpenAI(api_key=strTokenOpenAI)

def perguntarOPENAI(prompt: str) -> str:
    try:
        resp = clienteOpenAI.chat.completions.create(
            model='gpt-3.5-turbo',
            messages=[{'role': 'user', 'content': prompt}]
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ Erro OpenAI: {e}"

# DEEPSEEK 
def perguntarDEEPSEEK(prompt: str) -> str:
    try:
        payload = {
            'model': 'deepseek-chat',
            'messages': [{'role': 'user', 'content': prompt}],
            'temperature': 0.7
        }
        r = requests.post(
            'https://api.deepseek.com/v1/chat/completions',
            headers={
                'Authorization': f'Bearer {strTokenDeepseek}',
                'Content-Type': 'application/json'
            },
            json=payload
        )
        r.raise_for_status()
        return r.json()['choices'][0]['message']['content'].strip()
    except Exception as e:
        return f"❌ Erro DeepSeek: {e}"

# OPENROUTER 
def perguntarOpenRouter(prompt: str) -> str:
    try:
        payload = {
            'model': 'mistralai/mixtral-8x7b-instruct',
            'messages': [{'role': 'user', 'content': prompt}],
            'temperature': 0.7
        }
        r = requests.post(
            'https://openrouter.ai/api/v1/chat/completions',
            headers={
                'Authorization': f'Bearer {strTokenOpenRouter}',
                'Content-Type': 'application/json'
            },
            json=payload
        )
        r.raise_for_status()
        return r.json()['choices'][0]['message']['content'].strip()
    except Exception as e:
        return f"❌ Erro OpenRouter: {e}"


# Comandos do Bot
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Bot Multi-IA ativo!\n\n"
        "Comandos:\n"
        "/gemini pergunta - Usar Google Gemini\n"
        "/openai pergunta - Usar OpenAI GPT\n"
        "/deepseek pergunta - Usar DeepSeek\n"
        "/openrouter pergunta - Usar OpenRouter\n"
        "/todas pergunta - Perguntar para todas as IAs"
    )

async def cmd_gemini(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pergunta = " ".join(context.args)
    if not pergunta:
        await update.message.reply_text("⚠️ Uso: /gemini sua pergunta")
        return
    await update.message.reply_text("⏳ Consultando Gemini...")
    await update.message.reply_text(perguntarGEMINI(pergunta))

async def cmd_openai(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pergunta = " ".join(context.args)
    if not pergunta:
        await update.message.reply_text("⚠️ Uso: /openai sua pergunta")
        return
    await update.message.reply_text("⏳ Consultando OpenAI...")
    await update.message.reply_text(perguntarOPENAI(pergunta))

async def cmd_deepseek(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pergunta = " ".join(context.args)
    if not pergunta:
        await update.message.reply_text("⚠️ Uso: /deepseek sua pergunta")
        return
    await update.message.reply_text("⏳ Consultando DeepSeek...")
    await update.message.reply_text(perguntarDEEPSEEK(pergunta))

async def cmd_openrouter(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pergunta = " ".join(context.args)
    if not pergunta:
        await update.message.reply_text("⚠️ Uso: /openrouter sua pergunta")
        return
    await update.message.reply_text("⏳ Consultando OpenRouter...")
    await update.message.reply_text(perguntarOpenRouter(pergunta))

async def cmd_todas(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pergunta = " ".join(context.args)
    if not pergunta:
        await update.message.reply_text("⚠️ Uso: /todas sua pergunta")
        return
    await update.message.reply_text("⏳ Consultando todas as IAs...")
    resp = (
        f"💎 Gemini:\n{perguntarGEMINI(pergunta)}\n\n"
        f"🧠 OpenAI:\n{perguntarOPENAI(pergunta)}\n\n"
        f"🤖 DeepSeek:\n{perguntarDEEPSEEK(pergunta)}\n\n"
        f"🌐 OpenRouter:\n{perguntarOpenRouter(pergunta)}"
    )
    await update.message.reply_text(resp)

# ------------------------------
# Inicialização do Bot
# ------------------------------
def main():
    app = Application.builder().token(strTokenTelegramBot).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("gemini", cmd_gemini))
    app.add_handler(CommandHandler("openai", cmd_openai))
    app.add_handler(CommandHandler("deepseek", cmd_deepseek))
    app.add_handler(CommandHandler("openrouter", cmd_openrouter))
    app.add_handler(CommandHandler("todas", cmd_todas))

    print("🚀 Bot rodando...")
    app.run_polling()

if __name__ == "__main__":
    main()
