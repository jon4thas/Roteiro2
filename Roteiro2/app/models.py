# models.py - Responsável pelo gerenciamento dos dados dos alunos

class Student:
    def __init__(self, nome, email, idade, sexo, matricula, cpf):
        self.nome = nome
        self.email = email
        self.idade = idade
        self.sexo = sexo
        self.matricula = matricula
        self.cpf = cpf
