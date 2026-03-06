from flask import Flask, render_template_string
from flask_socketio import SocketIO, emit
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'hacker_secret_123'
# The "*" allows your friends to connect from any URL
socketio = SocketIO(app, cors_allowed_origins="*")

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>SECURE_PORTAL_v2.0</title>
    <style>
        body { background: #000; color: #0f0; font-family: 'Courier New', monospace; padding: 20px; overflow: hidden; }
        #terminal { height: 80vh; border: 1px solid #0f0; padding: 10px; overflow-y: auto; box-shadow: inset 0 0 10px #0f0; margin-bottom: 10px; }
        #input-area { display: flex; align-items: center; }
        input { background: transparent; border: none; color: #0f0; outline: none; flex: 1; font-family: inherit; font-size: 1.1em; }
        .msg { margin-bottom: 4px; word-break: break-all; }
        .system { color: #88ff88; font-weight: bold; }
        ::-webkit-scrollbar { width: 5px; }
        ::-webkit-scrollbar-thumb { background: #0f0; }
    </style>
</head>
<body>
    <div id="terminal"><div class="msg system">[SYS]: Connection established. Encryption active...</div></div>
    <div id="input-area">
        <span>anon@network:~$ </span>
        <input id="msg_input" autofocus autocomplete="off">
    </div>

    <!-- FIXED: Added the actual Socket.io library -->
    <script src="https://cdn.socket.io"></script>
    <script>
        var socket = io();
        var input = document.getElementById('msg_input');
        var terminal = document.getElementById('terminal');

        input.addEventListener('keypress', function(e) {
            if (e.key === 'Enter' && input.value.trim()) {
                socket.emit('message', input.value);
                input.value = '';
            }
        });

        socket.on('response', function(msg) {
            var div = document.createElement('div');
            div.className = 'msg';
            div.innerHTML = '[ANON]: ' + msg;
            terminal.appendChild(div);
            terminal.scrollTop = terminal.scrollHeight;
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@socketio.on('message')
def handle_message(msg):
    # Broadcast sends the message to EVERYONE connected
    emit('response', msg, broadcast=True)

if __name__ == '__main__':
    # Use port 5000 or the port provided by the host environment
    port = int(os.environ.get("PORT", 5000))
    socketio.run(app, host='0.0.0.0', port=port, debug=True)
