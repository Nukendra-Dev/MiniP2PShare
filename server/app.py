import os
from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
from cryptography.fernet import Fernet
import threading

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*")

# Load encryption key
with open("key.key", "rb") as f:
    key = f.read()
fernet = Fernet(key)

# Folder to save files
SAVE_FOLDER = "received_files"
os.makedirs(SAVE_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    filename = file.filename
    data = file.read()

    # Encrypt & send progress
    chunk_size = 4096
    total_size = len(data)
    saved_bytes = 0

    encrypted_data = b''
    for i in range(0, total_size, chunk_size):
        chunk = data[i:i+chunk_size]
        encrypted_chunk = fernet.encrypt(chunk)
        encrypted_data += fernet.decrypt(encrypted_chunk)  # Safe transaction
        saved_bytes += len(chunk)
        progress = int((saved_bytes / total_size) * 100)
        socketio.emit('file_progress', {'filename': filename, 'progress': progress})

    # Save decrypted file
    with open(os.path.join(SAVE_FOLDER, filename), 'wb') as f:
        f.write(encrypted_data)

    socketio.emit('file_done', {'filename': filename})
    return jsonify({'status': 'success', 'filename': filename})

if __name__ == '__main__':
    socketio.run(app, host='127.0.0.1', port=8080, debug=True)

