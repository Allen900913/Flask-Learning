from flask import Flask, render_template, request , redirect , url_for

app = Flask(__name__)

@app.route("/form")
def formPage():
    return render_template("form.html")




@app.route("/submit" , methods=["POST","GET"])
def submit():
    if request.method == "POST":
        user = request.form["user"]
        return redirect(url_for("success" , action = "post" , name = user))
    else:
        user = request.args["user"]
        return redirect(url_for("success" , action = "get" , name = user))
    

@app.route("/success/<action>/<name>")
def success(action , name):
    return "action => {} , name => {}".format(action , name)

if __name__ == "__main__":
    app.run()
