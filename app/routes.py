# app/routes.py

from app import app
from flask import request

items = []

@app.route('/')
def hello():
    return "Bienvenue dans le TP Docker - Version 2"

@app.route('/items', methods=['GET'])
def get_items():
    return {'items': items}

@app.route('/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    if item_id < len(items):
        return {'item': items[item_id]}
    else:
        return {'error': 'Item not found'}, 404

@app.route('/items', methods=['POST'])
def add_item():
    item = request.get_json()
    items.append(item)
    return {'message': 'Item added successfully'}, 201
@app.route('/student-info')
def student_info():
    return {
        "student_id": "YOUR_STUDENT_ID",
        "version": "2"
    }
