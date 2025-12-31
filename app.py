from flask import Flask, request, render_template
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="192.168.1.30",
    user="root",
    password="Jyothi",
    database="cloth_store",
    port = 3306
)

cursor = db.cursor()

@app.route("/", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        name = request.form["name"]
        phone = request.form["phone"]
        item = request.form["item"]
        size = request.form["size"]
        qty = request.form["qty"]
        remarks = request.form["remarks"]

        sql = """INSERT INTO sale_orders
                 (name, phone, item, size, qty, remarks)
                 VALUES (%s, %s, %s, %s, %s, %s)"""
        cursor.execute(sql, (name, phone, item, size, qty, remarks))
        db.commit()

        return "Order Submitted Successfully!"

    return render_template("index.html")

app.run(host="0.0.0.0", port=5000)
