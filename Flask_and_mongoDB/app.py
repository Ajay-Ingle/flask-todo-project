from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
import json
import os

app = Flask(__name__)

# LOAD ENV VARIABLES
load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)

db = client["assignmentDB"]
collection = db["users"]

# ----------------------------
# 1️⃣ API Route
# ----------------------------
@app.route('/api')
def api_data():
    try:
        # Fetch all documents from MongoDB
        documents = list(collection.find())
        
        # Convert ObjectId to string for JSON serialization
        for doc in documents:
            doc['_id'] = str(doc['_id'])
        
        return jsonify(documents)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ----------------------------
# 2️⃣ Form Route
# ----------------------------
@app.route('/', methods=["GET", "POST"])
def form():
    if request.method == "POST":
        try:
            name = request.form["name"]
            email = request.form["email"]

            collection.insert_one({
                "name": name,
                "email": email
            })

            return redirect(url_for("success"))

        except Exception as e:
            return render_template("form.html", error=str(e))

    return render_template("form.html")

@app.route('/success')
def success():
    return render_template("success.html")

@app.route('/submittodoitem', methods=["POST"])
def submit_todo_item():
    try:
        # Extract itemName and itemDescription from the POST request
        item_name = request.form["itemName"]
        item_desc = request.form["itemDescription"]
        # Store in MongoDB under a 'todos' collection
        todo_collection = db["todos"]
        todo_collection.insert_one({
            "itemName": item_name,
            "itemDescription": item_desc
        })
        # Redirect back to the todo page or return success
        return redirect(url_for("todo"))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)