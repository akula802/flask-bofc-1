# Main app

# Core library and/or django imports

# 3rd-party imports
from flask import Flask, render_template

# Local app imports



# Start here
app = Flask(__name__)


# Home page
@app.route('/')
def home():

    # return the final results
    return render_template('home.html')

