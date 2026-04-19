from flask import Flask, request, render_template, send_file
from googletrans import Translator
from PIL import Image
import qrcode
from rembg import remove

app = Flask(__name__)


@app.route('/')
def home ():
    return "Hello World"

@app.route('/calc',methods=["GET","POST"])
def calculator():

    if request.method == "POST":
        n1 = int(request.form.get('number1'))
        opr = request.form.get('opr')
        n2 = int(request.form.get('n2'))

        if opr == "+":
            result = n1 + n2
        
        # -,*,%
        # TASK

        return str(result)


    return render_template("calc.html")


@app.route('/translator', methods=['GET',"POST"])
def trans ():
    if request.method == "POST":
        text = request.form.get('text')
        code = request.form.get('code')

        translator = Translator()
        
        new_text = translator.translate(text=text,dest=code).text
        return render_template('trans.html',new_text=new_text)
    
    return render_template('trans.html')


@app.route('/imgs/<img_name>')
def imgs(img_name):
    return send_file(img_name)

@app.route('/qr',methods=['GET',"POST"])
def qr_code_generator():
    if request.method == "POST" : 
        url = request.form.get("url")
        img = qrcode.make(url)
        img_name = 'result.png'
        img.save(img_name)

        return render_template("qr.html", img_name=img_name)

    return render_template("qr.html")


@app.route('/bg',methods=['GET',"POST"])
def img_remove_bg():
    img_name = None
    if request.method == "POST" :
        img = request.files.get('img')
        img.save('original.png')

        input_img = Image.open('original.png')
        output_img = remove(input_img)
        img_name = "output.png"
        output_img.save(img_name)

    return render_template('bg.html', img_name=img_name)