# form.py - Formulário de cadastro de alunos com Flask-WTF

from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange


class StudentForm(FlaskForm):
    nome = StringField('Nome', validators=[DataRequired(message='Nome é obrigatório.')])
    email = StringField('E-mail', validators=[
        DataRequired(message='E-mail é obrigatório.'),
        Email(message='Informe um e-mail válido.')
    ])
    idade = IntegerField('Idade', validators=[
        DataRequired(message='Idade é obrigatória.'),
        NumberRange(min=1, message='Idade deve ser um valor positivo.')
    ])
    sexo = SelectField('Sexo', choices=[
        ('', 'Selecione...'),
        ('M', 'Masculino'),
        ('F', 'Feminino'),
        ('O', 'Outro')
    ], validators=[DataRequired(message='Sexo é obrigatório.')])
    matricula = StringField('Matrícula', validators=[DataRequired(message='Matrícula é obrigatória.')])
    cpf = StringField('CPF', validators=[DataRequired(message='CPF é obrigatório.')])
    submit = SubmitField('Cadastrar')

