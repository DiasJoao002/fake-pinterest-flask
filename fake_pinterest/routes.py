from fake_pinterest import app, database, bcrypt
from flask import render_template, url_for, redirect, flash
from fake_pinterest.models import Usuario, Foto
from flask_login import login_required, login_user, logout_user
from fake_pinterest.forms import FormLogin, FormCriarConta

@app.route('/', methods=['GET', 'POST'])
def homepage():
    formlogin = FormLogin()
    # Se for válido:
    if formlogin.validate_on_submit():
        usuario = Usuario.query.filter_by(email=formlogin.email.data).first()
        # Se existir um usuário correspondente ao e-mail:
        if usuario:
            # Verifica se a senha inserida corresponde à senha criptografada do banco de dados
            if bcrypt.check_password_hash(usuario.senha, formlogin.senha.data):
                flash('You were successfully logged in!', 'success')
                login_user(usuario)
                return redirect(url_for('perfil', usuario=usuario.username))
            else:
                flash('Invalid username or password. Plase try again.', 'error')
                return redirect(url_for('homepage'))
    return render_template('home.html', form=formlogin)


@app.route('/create-account', methods=['GET', 'POST'])
def createaccount():
    formcriarconta = FormCriarConta()
    # Só continua quando válido e quando o user clica no botão de submit
    if formcriarconta.validate_on_submit():
        # Processo de criptografia da senha com BCRYPT
        senha = bcrypt.generate_password_hash(formcriarconta.senha.data).decode('utf-8')
        usuario = Usuario(username = formcriarconta.username.data,
                          email = formcriarconta.email.data,
                          senha = senha)
        database.session.add(usuario)
        database.session.commit()

        login_user(usuario, remember=True)
        # Após a criação da conta, redireciona o user para o Perfil
        return redirect(url_for('perfil', usuario=formcriarconta.username.data))
    return render_template('criarconta.html', form=formcriarconta)


@app.route('/perfil/<usuario>')
@login_required
def perfil(usuario):
    return render_template('perfil.html', usuario=usuario)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('homepage'))
