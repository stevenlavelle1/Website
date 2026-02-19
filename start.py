from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Website</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 50px; }
            h1 { color: #333; }
        </style>
    </head>
    <body>
        <h1>Welcome to My Website</h1>
        <p>This is a simple website built with Flask and Python.</p>
        <a href="/about">About</a>
    </body>
    </html>
    '''

@app.route('/about')
def about():
    return '<h1>About</h1><p>This is the about page.</p><a href="/">Home</a>'

if __name__ == '__main__':
    app.run(debug=True)