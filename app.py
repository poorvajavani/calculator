from flask import Flask, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculator():
    result = ''
    if request.method == 'POST':
        try:
            x = float(request.form['x'])
            y = float(request.form['y'])
            op = request.form['op']
            if op == '+':
                result = x + y
            elif op == '-':
                result = x - y
            elif op == '*':
                result = x * y
            elif op == '/':
                result = x / y if y != 0 else 'Cannot divide by zero'
            else:
                result = 'Invalid operation'
        except Exception as e:
            result = f'Error: {e}'
    return f'''
        <html>
        <head>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    background: #f4f4f4;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                }}
                .calculator {{
                    background: #fff;
                    padding: 30px 40px;
                    border-radius: 10px;
                    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
                }}
                input, select, button {{
                    margin: 8px 4px;
                    padding: 8px;
                    font-size: 1em;
                    border-radius: 4px;
                    border: 1px solid #ccc;
                }}
                button {{
                    background: #007bff;
                    color: #fff;
                    border: none;
                    cursor: pointer;
                }}
                button:hover {{
                    background: #0056b3;
                }}
                .result {{
                    margin-top: 16px;
                    font-weight: bold;
                    color: #333;
                }}
            </style>
        </head>
        <body>
            <div class="calculator">
                <form method="post">
                    <input name="x" type="number" step="any" required>
                    <select name="op">
                        <option value="+">+</option>
                        <option value="-">-</option>
                        <option value="*">*</option>
                        <option value="/">/</option>
                    </select>
                    <input name="y" type="number" step="any" required>
                    <button type="submit">Calculate</button>
                </form>
                <div class="result">Result: {result}</div>
            </div>
        </body>
        </html>
    '''

# ...existing code...
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
# ...existing code...