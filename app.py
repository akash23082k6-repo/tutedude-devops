from flask import Flask, jsonify, render_template

import json

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to Tutedude DevOps Project"

@app.route('/api')
def api():
    with open('data.json', 'r') as file:
        data = json.load(file)
    return jsonify(data)

@app.route('/todo')
def todo():
    return render_template('todo.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
