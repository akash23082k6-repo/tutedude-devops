
from flask import Flask, jsonify, request, render_template
from pymongo import MongoClient
from dotenv import load_dotenv
import json
import os

app = Flask(__name__)

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")

client = MongoClient(MONGODB_URI)
db = client["TutedudeDB"]
todo_collection = db["todo_items"]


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


@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():
    item_name = request.form.get('itemName')
    item_description = request.form.get('itemDescription')

    if not item_name or not item_description:
        return jsonify({"error": "Both fields are required"}), 400

    todo_collection.insert_one({
        "itemName": item_name,
        "itemDescription": item_description
    })

    return jsonify({
        "message": "To-Do item saved successfully"
    }), 201


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

