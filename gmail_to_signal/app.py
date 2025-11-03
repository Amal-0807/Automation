import base64
import os.path
import json
from flask import Flask, request, jsonify
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from pysignald import SignaldAPI
from pysignald.types import SendMessageRequest

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']
# This should be the path to the signald socket file.
# The default path is /var/run/signald/signald.sock
SIGNAL_SOCKET_PATH = os.environ.get('SIGNAL_SOCKET_PATH', '/var/run/signald/signald.sock')

# This should be your phone number in E.164 format (e.g., +1234567890).
YOUR_PHONE_NUMBER = os.environ.get('YOUR_PHONE_NUMBER')

app = Flask(__name__)

def get_gmail_service():
    """Shows basic usage of the Gmail API.
    Lists the user's Gmail labels.
    """
    creds = None
    # The file token.json stores the user's access and refresh tokens.
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    if not creds or not creds.valid:
        raise Exception("Gmail credentials not found or invalid. Please run authenticate_gmail.py first.")

    service = build('gmail', 'v1', credentials=creds)
    return service

def find_plain_text_body(parts):
    """Recursively finds the plain text body in an email."""
    for part in parts:
        if part.get('mimeType') == 'text/plain':
            return base64.urlsafe_b64decode(part.get('body').get('data')).decode('utf-8')
        elif part.get('mimeType') == 'multipart/alternative':
            return find_plain_text_body(part.get('parts'))
    return None


def send_signal_message(message_body):
    """Sends a message to your Signal account."""
    if not YOUR_PHONE_NUMBER:
        print("Error: YOUR_PHONE_NUMBER environment variable is not set.")
        return

    api = SignaldAPI(SIGNAL_SOCKET_PATH)
    request = SendMessageRequest(
        account=YOUR_PHONE_NUMBER,
        recipient_address={ 'number': YOUR_PHONE_NUMBER },
        message_body=message_body
    )
    response = api.send(request, block=True)
    if response and response.results:
        print("Signal message sent successfully.")
    else:
        print(f"Error sending Signal message: {response}")

@app.route('/webhook', methods=['POST'])
def gmail_webhook():
    data = request.json
    print(f"Received data from Gmail: {data}")

    # The message data is base64url encoded.
    message_data = base64.urlsafe_b64decode(data['message']['data'].encode('ASCII'))
    message = json.loads(message_data)
    email_address = message['emailAddress']
    history_id = message['historyId']

    service = get_gmail_service()

    # Get the message ID from the history.
    history = service.users().history().list(userId='me', startHistoryId=history_id).execute()
    messages = []
    if 'history' in history:
        for history_record in history['history']:
            if 'messages' in history_record:
                messages.extend(history_record['messages'])

    if not messages:
        return jsonify({'status': 'error', 'message': 'No new messages found in history.'}), 200

    for message in messages:
        message_id = message['id']
        # Get the message itself.
        msg = service.users().messages().get(userId='me', id=message_id, format='full').execute()

        # Extract the body.
        payload = msg['payload']
        body = ""
        if 'parts' in payload:
            body = find_plain_text_body(payload['parts'])
        else:
            body = base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8')

        if body:
            print(f"Email body: {body}")
            send_signal_message(body)
        else:
            print("No plain text body found in the email.")

    return jsonify({'status': 'success'}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
