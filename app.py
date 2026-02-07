from flask import Flask, render_template, request, redirect, url_for
import datetime
from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

def create_app():
    app = Flask(__name__)

    client = MongoClient(os.getenv("MONGO_URI"))
    app.db = client.RajaBlog

    @app.route("/")
    def index():
        return redirect(url_for("home"))
    
    @app.route("/home", methods =["GET","POST"])
    def home():

        if request.method == "POST":
            
            date = datetime.datetime.today().strftime("%d-%m-%Y")
            entry_content = request.form.get("content")
            if entry_content:
                app.db.entries.insert_one({"content": entry_content, "date": date})
                return redirect(url_for("home"))

        entries_updated =[
            (
                entry["content"],
                entry["date"],
                datetime.datetime.strptime(entry["date"], "%d-%m-%Y").strftime("%b %d")
            )
            for entry in app.db.entries.find({})
        ]
            
        return render_template("index.html", entries = entries_updated)
    return app