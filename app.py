import os
from flask import Flask, request
import requests
from dotenv import load_dotenv

load_dotenv()

PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")
VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")
FB_API_VERSION = os.getenv("FB_API_VERSION", "v17.0")
GRAPH_API_URL = f"https://graph.facebook.com/{FB_API_VERSION}/me/messages"

app = Flask(__name__)


@app.route('/', methods=['GET'])
def index():
    return "Swertres Results Messenger Bot - webhook is running", 200


@app.route('/webhook', methods=['GET'])
def verify():
    """Webhook verification endpoint used by Facebook when you register the webhook URL.

    Facebook will send hub.mode, hub.verify_token and hub.challenge as query params.
    If verify_token matches your VERIFY_TOKEN, return the challenge value.
    """
    mode = request.args.get('hub.mode')
    token = request.args.get('hub.verify_token')
    challenge = request.args.get('hub.challenge')

    if mode == 'subscribe' and token == VERIFY_TOKEN:
        return challenge, 200
    return 'Verification token mismatch', 403


@app.route('/webhook', methods=['POST'])
def webhook():
    """Receive incoming webhook events from Facebook and respond.

    This simple handler supports text messages and postbacks and replies with a
    minimal echo/command behavior.
    """
    data = request.get_json()

    if data.get('object') == 'page':
        for entry in data.get('entry', []):
            for messaging in entry.get('messaging', []):
                sender_id = messaging.get('sender', {}).get('id')
                # Messages
                if messaging.get('message'):
                    text = messaging['message'].get('text')
                    if text:
                        text_clean = text.strip().lower()
                        if text_clean == 'hi' or text_clean == 'hello':
                            reply = "Hello! Send 'results' to get the latest swertres results."
                        elif text_clean == 'results':
                            # TODO: integrate with your results source and return real data
                            reply = "Latest swertres results: (placeholder)\n1-2-3"
                        else:
                            reply = f"You said: {text}"
                        send_message(sender_id, reply)
                # Postbacks (button presses)
                elif messaging.get('postback'):
                    payload = messaging['postback'].get('payload')
                    send_message(sender_id, f"Postback received: {payload}")
        return 'EVENT_RECEIVED', 200

    return 'Not a page event', 404


def send_message(recipient_id, message_text):
    """Send a text message to a recipient using the Send API."""
    if not PAGE_ACCESS_TOKEN:
        app.logger.error('PAGE_ACCESS_TOKEN is not set')
        return None

    params = {"access_token": PAGE_ACCESS_TOKEN}
    headers = {"Content-Type": "application/json"}
    data = {
        "recipient": {"id": recipient_id},
        "message": {"text": message_text}
    }

    resp = requests.post(GRAPH_API_URL, params=params, json=data, headers=headers)
    if resp.status_code != 200:
        app.logger.error('Failed to send message: %s', resp.text)
    return resp


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
