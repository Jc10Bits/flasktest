import os
from flask import Flask, render_template


def create_app():
    app = Flask(__name__, static_folder='static', template_folder='templates')

    @app.route('/')
    def index():
        return render_template('index.html')

    return app


def get_run_options():
    """Return run options for the Flask app.

    Reads the `PORT` and `HOST` environment variables. Defaults to port 5000
    and host 0.0.0.0.
    """
    port = int(os.environ.get('PORT') or 5000)
    host = os.environ.get('HOST', '0.0.0.0')
    debug_val = os.environ.get('FLASK_DEBUG')
    debug = True if debug_val is None else debug_val not in ('0', 'false', 'False')
    return {'host': host, 'port': port, 'debug': debug}


# Expose a top-level WSGI application for servers like gunicorn to import.
# This lets us support both the factory pattern and direct imports.
app = create_app()


if __name__ == '__main__':
    opts = get_run_options()
    app.run(**opts)
