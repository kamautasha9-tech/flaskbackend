# import flask

from flask import*

# initialize our app

app=Flask(__name__)

# creating routes

@app.route("/api/home")

# define function

def home():
   return jsonify({"message":"Welcome to home API"})

# API for products

@app.route("/api/products")

def products():
   return jsonify({"message": "welcome to products api"})

# endpoint to calculate two numbers

@app.route("/api/calc",methods=["POST"])

def calc ():
   num1=request.form["num1"]
   num2=request.form["num2"]
   sum=int(num1)+int(num2)
   return jsonify ({"The sum is":sum})

@app.route("/api/simpleinterest",methods=["POST"])
def simpleinterest():
   principle=request.form["principle"]
   rate=request.form["rate"]
   time=request.form["time"]
   simpleinterest=int(principle)*int(rate)*int(time)/100
   return jsonify ({"The simple interest is":simpleinterest})
   



















# running the app

app.run(debug=True)