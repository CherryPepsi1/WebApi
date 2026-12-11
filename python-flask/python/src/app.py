from flask import Flask
from controllers.ping_controller import ping_bp
from controllers.user_controller import user_bp

app = Flask(__name__)

app.register_blueprint(ping_bp, url_prefix='/api/ping')
app.register_blueprint(user_bp, url_prefix='/api/users')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)