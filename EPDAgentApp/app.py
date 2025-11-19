from flask import Flask, render_template, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from bson import ObjectId
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# MongoDB connection
MONGODB_URI = os.getenv("MONGODB_URI", "mongodb+srv://ankit110705262_db_user:QuFRvgDo3MLSJ656@cluster0.amtzp3t.mongodb.net/?appName=Cluster0")
DATABASE_NAME = os.getenv("DATABASE_NAME", "partner_onboarding")

def get_db():
    """Get MongoDB database connection"""
    try:
        client = MongoClient(MONGODB_URI)
        db = client[DATABASE_NAME]
        return db
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")
        return None

def serialize_doc(doc):
    """Convert MongoDB document to JSON serializable format"""
    if doc is None:
        return None
    if isinstance(doc, dict):
        result = {}
        for key, value in doc.items():
            if isinstance(value, ObjectId):
                result[key] = str(value)
            elif isinstance(value, datetime):
                result[key] = value.isoformat()
            elif isinstance(value, dict):
                result[key] = serialize_doc(value)
            elif isinstance(value, list):
                result[key] = [serialize_doc(item) for item in value]
            else:
                result[key] = value
        return result
    return doc

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/partner-profile')
def get_partner_profile():
    """Get partner profile data from Profiles collection"""
    try:
        db = get_db()
        if db is None:
            return jsonify({"error": "Database connection failed"}), 500
        
        # Get partner profile from Profiles collection
        collection = db.Profiles
        partner = collection.find_one()
        
        if partner:
            partner = serialize_doc(partner)
            # Extract partner name
            partner_name = partner.get('name') or partner.get('Partner Name') or partner.get('partner_name') or 'N/A'
            return jsonify({
                "data": partner, 
                "partner_name": partner_name,
                "exists": True
            })
        else:
            return jsonify({"data": None, "partner_name": None, "exists": False})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/materials')
def get_materials():
    """Get materials data from Materials collection"""
    try:
        db = get_db()
        if db is None:
            return jsonify({"error": "Database connection failed"}), 500
        
        # Get materials from Materials collection
        collection = db.Materials
        materials = list(collection.find())
        
        if materials:
            materials = [serialize_doc(m) for m in materials]
            return jsonify({"data": materials, "exists": True})
        else:
            return jsonify({"data": [], "exists": False})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/package-instruction')
def get_package_instruction():
    """Get package instruction data from Package Instruction collection"""
    try:
        db = get_db()
        if db is None:
            return jsonify({"error": "Database connection failed"}), 500
        
        # Get package instructions from Package Instruction collection
        collection = db["Pacakge Instruction"]
        package_instructions = list(collection.find())
        
        if package_instructions:
            package_instructions = [serialize_doc(pi) for pi in package_instructions]
            return jsonify({"data": package_instructions, "exists": True})
        else:
            return jsonify({"data": [], "exists": False})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/delivery-instruction')
def get_delivery_instruction():
    """Get delivery instruction data from Delivery Instruction collection"""
    try:
        db = get_db()
        if db is None:
            return jsonify({"error": "Database connection failed"}), 500
        
        # Get delivery instructions from Delivery Instruction collection
        collection = db["Delivery Instruction"]
        delivery_instructions = list(collection.find())
        
        if delivery_instructions:
            delivery_instructions = [serialize_doc(di) for di in delivery_instructions]
            return jsonify({"data": delivery_instructions, "exists": True})
        else:
            return jsonify({"data": [], "exists": False})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)

