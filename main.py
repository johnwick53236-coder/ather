import os
from flask import Flask
from flask_socketio import SocketIO, emit

app = Flask(__name__)
# J.A.R.V.I.S. Secure Encryption Key
app.config['SECRET_KEY'] = 'stark_industries_relay'
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def health_check():
    return "J.A.R.V.I.S. Relay: ONLINE", 200

@socketio.on('message')
def handle_message(data):
    # Relaying data to all connected nodes
    emit('message', data, broadcast=True, include_self=False)

if __name__ == '__main__':
    # Render provides a PORT environment variable automatically
    port = int(os.environ.get("PORT", 5000))
    socketio.run(app, host='0.0.0.0', port=port)