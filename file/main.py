from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return "<p>Hitung usia anda disini</p><br/><a href='/usia'>masuk ke perhitungan</a>"

@app.route("/usia", methods=['GET', 'POST'])
def lanjut():    
    if request.method == 'POST':
        tahun_lahir = int(request.form['tahun_lahir'])
        tahun_ini = int(2025)
        usia = int(tahun_ini - tahun_lahir)
        return render_template('usia.html', usia= usia)
    return render_template('usia.html')
  


