from flask import Flask, request, render_template
from googletrans import Translator

app = Flask(__name__)


@app.route('/')
def home ():
    return "Welcome To Home !"


@app.route('/calc',methods=["GET","POST"])
def calculator():
    if request.method == "POST":
        n1 = int(request.form.get('n1'))
        opr = request.form.get('opr')
        n2 = int(request.form.get('n2'))

        if opr == "+":
            result = n1 + n2

        elif opr == '-' : 
            result = n1 - n2

        return str(result)

        
    return render_template('calc.html')


@app.route('/lang',methods=["GET","POST"])
def language():
    if request.method == "POST":
        text = request.form.get('text')
        to = request.form.get('to')
        trans = Translator()
        
        return trans.translate(text, dest=to).text
    
    return render_template('language.html')