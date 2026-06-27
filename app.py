from flask import Flask, request, jsonify

app = Flask(__name__)

greetings = [
    {"id": 1, "language": "English", "greeting": "Hello"},
    {"id": 2, "language": "Spanish", "greeting": "Hola"},
    {"id": 3, "language": "French", "greeting": "Bonjour"},
    {"id": 4, "language": "German", "greeting": "Hallo"}
]
next_id = 5

@app.route('/')
def home():
    return "Welcome to Greetings API! Use /greetings"

@app.route('/greetings')
def get_all():
    return jsonify(greetings)

@app.route('/greetings/<language>')
def get_by_language(language):
    found = [g for g in greetings if g['language'].lower() == language.lower()]
    if found:
        return jsonify(found[0])
    return jsonify({"error": "Language not found"}), 404

@app.route('/greetings', methods=['POST'])
def add_greeting():
    global next_id
    data = request.get_json()
    if not data or 'language' not in data or 'greeting' not in data:
        return jsonify({"error": "Missing language or greeting"}), 400
    new = {
        "id": next_id,
        "language": data['language'],
        "greeting": data['greeting']
    }
    greetings.append(new)
    next_id += 1
    return jsonify(new), 201

@app.route('/greetings/<language>', methods=['DELETE'])
def delete_greeting(language):
    global greetings
    before = len(greetings)
    greetings = [g for g in greetings if g['language'].lower() != language.lower()]
    if len(greetings) == before:
        return jsonify({"error": "Language not found"}), 404
    return jsonify({"message": f"Deleted greeting for {language}"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)