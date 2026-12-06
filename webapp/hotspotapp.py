from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("hotspotindex.html")

@app.route("/hotspots")
def hotspots():
    return render_template("hotspot_iframe.html")

if __name__ == "__main__":
    app.run(debug=True)
