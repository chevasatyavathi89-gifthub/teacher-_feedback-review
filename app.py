from flask import Flask, render_template, request, redirect
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017/")
db = client["feedbackDB"]
collection = db["reviews"]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    review = request.form['review']

    collection.insert_one({
        "name": name,
        "review": review
    })

    return redirect('/reviews')

@app.route('/reviews')
def reviews():
    all_reviews = collection.find()
    return render_template('reviews.html', reviews=all_reviews)

if __name__ == '__main__':
    app.run(debug=True)