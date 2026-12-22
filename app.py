from flask import Flask,render_template
from compte import bp_compte

app = Flask(__name__)

app.register_blueprint(bp_compte,url_prefix='/Compte')

@app.route('/')
def accueil():
    return render_template ("index.jinja")

if __name__ =='__main__':
    app.run(debug=True)