from flask import Flask, request
from modules import add, subtract, multiply, divide
from cred import HOST, PORT, DEBUG

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>Simple Calculator</h2>

    <form action="/calculate">
        Number 1:
        <input type="number" name="num1" required><br><br>

        Number 2:
        <input type="number" name="num2" required><br><br>

        <select name="operation">
            <option value="add">Addition</option>
            <option value="subtract">Subtraction</option>
            <option value="multiply">Multiplication</option>
            <option value="divide">Division</option>
        </select>

        <br><br>

        <input type="submit" value="Calculate">
    </form>
    """

@app.route("/calculate")
def calculate():
    num1 = float(request.args.get("num1"))
    num2 = float(request.args.get("num2"))
    operation = request.args.get("operation")

    if operation == "add":
        result = add(num1, num2)
    elif operation == "subtract":
        result = subtract(num1, num2)
    elif operation == "multiply":
        result = multiply(num1, num2)
    elif operation == "divide":
        result = divide(num1, num2)
    else:
        result = "Invalid Operation"

    return f"""
    <h2>Result: {result}</h2>
    <a href="/">Back to Calculator</a>
    """

if __name__ == "__main__":
    app.run(host=HOST, port=PORT, debug=DEBUG)