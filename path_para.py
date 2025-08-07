from flask import Flask

app = Flask(__name__)

@app.route("/data/appinfo/<name>" , methods=["GET"])
def DataName(name):
    print(type(name))
    return "String => {}".format(name)

@app.route("/data/appinfo/id/<int:id>" , methods=["GET"])
def DataId(id):
    print(type(id))
    return "int => {}".format(id)

@app.route("/data/appinfo/version/<float:version>" , methods=["GET"])
def DataVersion(version):
    print(type(version))
    return "Float => {}".format(version)


if __name__ == "__main__":
    app.run()
