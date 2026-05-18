# controllerAluno.py - Intermediário entre as rotas e o modelo Student

from app.models import Student


class ControllerAluno:
    # Atributo de classe: lista compartilhada entre todas as instâncias
    alunos = []

    @classmethod
    def cadastrar(cls, nome, email, idade, sexo, matricula, cpf):
        """Cria um novo aluno e adiciona à lista."""
        novo_aluno = Student(nome, email, idade, sexo, matricula, cpf)
        cls.alunos.append(novo_aluno)

    @classmethod
    def listar(cls):
        """Retorna a lista de alunos como lista de dicionários."""
        return [
            {
                'nome': a.nome,
                'email': a.email,
                'idade': a.idade,
                'sexo': a.sexo,
                'matricula': a.matricula,
                'cpf': a.cpf,
            }
            for a in cls.alunos
        ]

    @classmethod
    def total(cls):
        """Retorna o total de alunos cadastrados."""
        return len(cls.alunos)
