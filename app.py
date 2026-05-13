from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="2008",
    database="portfolio_db"
)

cursor = db.cursor()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():

    feedback_type = request.form['feedback_type']
    rating = request.form['rating']
    feedback_message = request.form['feedback_message']

    sql = """
    INSERT INTO feedback
    (feedback_type, rating, feedback_message)
    VALUES (%s, %s, %s)
    """

    values = (
        feedback_type,
        rating,
        feedback_message
    )

    cursor.execute(sql, values)

    db.commit()

    return "Feedback Submitted Successfully!"

app.run(debug=True)