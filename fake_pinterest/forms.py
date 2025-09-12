# Criar os formulários do site

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from fake_pinterest.models import Usuario

class FormLogin(FlaskForm):
    email = StringField("E-mail", validators=[DataRequired(), Email()])
    senha = PasswordField("Password", validators=[DataRequired()])
    btn_submit = SubmitField("Sign In")

class FormCriarConta(FlaskForm):
    email = StringField("E-mail", validators=[DataRequired(), Email()])
    username = StringField("Username", validators=[DataRequired()])
    senha = PasswordField('Password', validators=[DataRequired(), Length(8)])
    confirmar_senha = PasswordField('Confirm your password', validators=[DataRequired(), EqualTo("senha")])
    btn_submit = SubmitField('Create account')

    def validate_email(self, email):
        # Verifica se o atributo 'email' do usuário é igual à informação preenchida no campo de email do form
        user = Usuario.query.filter_by(email = email.data).first()
        # se for, significa que o e-mail já está cadastrado
        if user:
            return ValidationError(message="E-mail already in use. Sign In to continue.")
    
    def validate_username(self, username):
        username = Usuario.query.filter_by(username = username.data).first()
        if username:
            return ValidationError(message="Username already in use. Choose another one.")