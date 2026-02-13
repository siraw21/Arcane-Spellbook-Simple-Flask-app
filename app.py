from flask import Flask
from routes.main import arcane_bp

app = Flask(__name__)
app.register_blueprint(arcane_bp)

if __name__ == '__main__':
    app.run(debug=True)