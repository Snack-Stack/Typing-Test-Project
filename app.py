from flask import Flask
import os

PORT =  os.environ.get('PORT', 5000)
app = Flask(__name__)

@app.route('/')
def index():
    message = "Hello User --> This is automated build using jenkins 🚀"
    return message

if __name__ == "__main__":
    app.run(debug=True, port=PORT, host='0.0.0.0')
