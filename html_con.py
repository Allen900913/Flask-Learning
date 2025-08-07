from flask import Flask , render_template

app = Flask(__name__)

@app.route("/")
@app.route("/hello")
def hello():
    return "hello Flask"

@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/text")
def text():
    return '<html><body><h1>Hello World</h1></body></html>'


@app.route("/page/text")
def pagetext():
    return render_template("page.html" , text = "Hello World")

@app.route("/page/app")
def pageAppInfo():
    appInfo = {
        "id" : 1,
        "name" : "Pyhon Flask",
        "version" : "1.0.0",
        "author" : "Curry",
        "remark" : "python - web framework"
    }
    return render_template("page.html" , appInfo = appInfo)

@app.route("/page/data")
def pageData():
    data = {
        "01" : "Text Text Text",
        "02" : "Text Text Text",
        "03" : "Text Text Text"
    }
    return render_template("page.html" , data = data)


@app.route('/static')
def staticpage():
    return render_template('static.html')

if __name__ == "__main__":
    app.run()
