from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('web.html')


@app.route("/lv1")
def lv1():
    return render_template("lv1.html")

@app.route("/lv2")
def lv2():
    return render_template("lv2.html")

@app.route("/lv3")
def lv3():
    return render_template("lv3.html")


if __name__ == '__main__':
    app.run(debug=True)
