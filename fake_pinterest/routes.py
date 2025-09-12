from fake_pinterest import app
from flask import render_template, url_for
from flask_login import login_required
from fake_pinterest.forms import FormLogin, FormCriarConta

@app.route('/', methods=['GET', 'POST'])
def homepage():
    formlogin = FormLogin()
    return render_template('home.html', form=formlogin)

@app.route('/create-account', methods=['GET', 'POST'])
def createaccount():
    formcriarconta = FormCriarConta()
    return render_template('criarconta.html', form=formcriarconta)

@app.route('/perfil/<usuario>')
@login_required
def perfil(usuario):
    return render_template('perfil.html', usuario=usuario)
