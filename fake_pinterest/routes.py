from fake_pinterest import app
from flask import render_template, url_for
from flask_login import login_required

@app.route('/')
def homepage():
    return render_template('home.html')

@app.route('/perfil/<usuario>')
@login_required
def perfil(usuario):
    return render_template('perfil.html', usuario=usuario)