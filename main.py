from flask import Flask, request
import requests
import os

app = Flask(__name__)

BOT_TOKEN = os.environ.get("8187215873:AAE2-i_mfw0BnDuWG04tFlr-GJwFa_gnAqA")
CHAT_ID = os.environ.get("-4897835726")

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    if not data:
        return "No JSON received", 400

    msg = f"📊 <b>Sinal Detectado!</b>\n\n" \
          f"Par: {data.get('pair','--')}\n" \
          f"Direção: {data.get('direction','--')}\n" \
          f"Expiração: {data.get('expiration_minutes','--')} min\n" \
          f"Preço: {data.get('price','--')}\n" \
          f"Motivo: {data.get('reason','--')}\n" \
          f"Hora: {data.get('time','--')}"

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": msg,
        "parse_mode": "HTML"
    }
    requests.post(url, json=payload)
    return "ok", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)