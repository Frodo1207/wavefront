from flask import Flask, send_from_directory
import os
from api import bp as api_bp

def create_app():
    app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), '../frontend'), static_url_path='/')
    app.register_blueprint(api_bp)

    @app.route('/')
    def root():
        return send_from_directory(app.static_folder, 'index.html')

    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
