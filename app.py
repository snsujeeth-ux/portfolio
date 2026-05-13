from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database
conn = sqlite3.connect("feedback.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS feedback(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    feedback_type TEXT,
    rating TEXT,
    feedback TEXT
)
""")

conn.commit()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():

    feedback_type = request.form.get('feedback_type')
    rating = request.form.get('rating')
    feedback = request.form.get('feedback')

    cursor.execute(
        "INSERT INTO feedback(feedback_type, rating, feedback) VALUES (?, ?, ?)",
        (feedback_type, rating, feedback)
    )

    conn.commit()

    return "Feedback Submitted Successfully!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)