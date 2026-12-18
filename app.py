from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>DevOps Demo App</title>
        <style>
            body { font-family: Arial, sans-serif; background: #f2f5f9;
                   display: grid; place-items: center; min-height: 100vh; margin: 0; }
            .card { background: white; padding: 40px; border-radius: 14px;
                    box-shadow: 0 8px 28px #0001; text-align: center; max-width: 520px; }
            h1 { color: #183153; }
            .status { color: #16834a; font-weight: bold; }
            code { background: #eef2f7; padding: 4px 8px; border-radius: 5px; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Welcome to the DevOps Demo App!</h1>
            <p>Your Flask application is running successfully.</p>
            <p class="status">● Application Status: Online</p>
            <p>Deployed using <b>GitHub + Jenkins + Docker</b>.</p>
            <p>Health endpoint: <code>/health</code></p>
        </div>
    </body>
    </html>
    '''

@app.route("/health")
def health():
    return jsonify(
        status="healthy",
        application="DevOps Demo App",
        timestamp=datetime.utcnow().isoformat() + "Z"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
