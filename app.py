from flask import Flask, request, jsonify, send_from_directory, abort
import os

app = Flask(__name__)
STORAGE_FOLDER = "storage"

# Создаем папку для хранения, если нет
os.makedirs(STORAGE_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return "Привет! Это облачное приложение для загрузки файлов."

@app.route("/upload", methods=["POST"])
def upload_file():
    if 'file' not in request.files:
        return "Файл не найден в запросе", 400
    
    file = request.files['file']
    if file.filename == '':
        return "Имя файла отсутствует", 400
    
    filepath = os.path.join(STORAGE_FOLDER, file.filename)
    file.save(filepath)
    return f"Файл {file.filename} успешно загружен."

@app.route("/list")
def list_files():
    files = os.listdir(STORAGE_FOLDER)
    return jsonify(files)

@app.route("/files/<filename>")
def get_file(filename):
    try:
        return send_from_directory(STORAGE_FOLDER, filename, as_attachment=True)
    except FileNotFoundError:
        abort(404, description="Файл не найден")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)