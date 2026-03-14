from flask import Flask, Response
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/')
def index():
    return 'Welcome to the XML REST Service!'

if __name__ == '__main__':
    app.run(debug=True)
