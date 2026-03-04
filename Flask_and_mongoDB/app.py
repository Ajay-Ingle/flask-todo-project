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

@app.route("/submittodoitem", methods=["POST"])
def submit_todo():
    itemName = request.form.get("itemName")
    itemDescription = request.form.get("itemDescription")

    collection.insert_one({
        "itemName": itemName,
        "itemDescription": itemDescription
    })

    return "Item Saved!"

if __name__ == "__main__":
    app.run(debug=True)