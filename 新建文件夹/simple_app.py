from flask import Flask
import time

app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello, World!'

if __name__ == '__main__':
    print("Starting simple server...")
    app.run(debug=False, host='127.0.0.1', port=5001)
