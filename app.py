from flask import Flask, render_template, request
from lda_engine.lda_model import LDAModel

app = Flask(__name__)
lda = LDAModel()

@app.template_filter("highlight")
def highlight(text, keywords):
    for kw in keywords:
        text = text.replace(kw, f"<mark>{kw}</mark>")
    return text

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/lda", methods=["POST"])
def lda_route():
    num_words = int(request.form.get("num_words", 10))
    topics = lda.get_topics(num_words=num_words)
    return render_template("results.html", topics=topics, lda=lda)

@app.route("/lda_vis")
def lda_vis():
    return render_template("lda_vis.html")

if __name__ == "__main__":
    app.run(debug=True)
