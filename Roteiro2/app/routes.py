from app import app
from flask import render_template, redirect, url_for
from app.form import StudentForm
from app.controllerAluno import ControllerAluno


@app.route('/')
def homepage():
    return render_template('index.html')


@app.route('/sobre')
def sobre():
    return render_template('sobre.html')


@app.route('/contato')
def contato():
    return render_template('contato.html')


@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    form = StudentForm()
    if form.validate_on_submit():  # POST com dados válidos
        ControllerAluno.cadastrar(
            nome=form.nome.data,
            email=form.email.data,
            idade=form.idade.data,
            sexo=form.sexo.data,
            matricula=form.matricula.data,
            cpf=form.cpf.data
        )
        return redirect(url_for('listagem'))
    return render_template('cadastro.html', form=form)


@app.route('/alunos')
def listagem():
    alunos = ControllerAluno.listar()
    return render_template('listagem.html', alunos=alunos)

