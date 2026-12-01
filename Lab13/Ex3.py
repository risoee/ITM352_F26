
from flask import Flask, render_template_string
import requests

app = Flask(__name__)

@app.route("/")
def index():
    url = "https://meme-api.com/gimme/wholesomememes"
    response = requests.request("GET", url)
    meme = response.json()

    meme_url = meme["url"]
    subreddit = meme["subreddit"]

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Memes'R'Us</title>
        <meta charset="UTF-8" name="viewport"
        content="width=device-width, initial-scale=0.8">
        <meta http-equiv="refresh"
        content="10; url=http://127.0.0.1:5000" />
    </head>

    <body>
        <h1>Welcome to Memes'R'Us!</h1>
        <h2>Here is your wholesome meme:</h2>

        <img src="{{ meme_url }}" width="500">

        <p>Source: r/{{ subreddit }}</p>
    </body>
    </html>
    """

    return render_template_string(
        html,
        meme_url=meme_url,
        subreddit=subreddit
    )

if __name__ == "__main__":
    app.run(debug=True)
