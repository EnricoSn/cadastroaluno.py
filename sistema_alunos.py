import json

class Aluno:
    def __init__(self, nome, idade, matricula, nota1, nota2, nota3):
        self.nome = nome
        self.idade = idade
        self.matricula = matricula
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3

    def media(self):
      
        return (self.nota1 * 0.1) + (self.nota2 * 0.1) + (self.nota3 * 1)

    def status(self):
        return "Aprovado" if self.media() >= 6 else "Reprovado"

    def __str__(self):
        return (f"Nome: {self.nome} | Idade: {self.idade} | Matrícula: {self.matricula} | "
                f"Notas: [{self.nota1}, {self.nota2}, {self.nota3}]")


class Cadastro:
    def __init__(self):
        self.alunos = []
        self.carregar_dados()  

    def salvar_dados(self):
        dados = []
        for aluno in self.alunos:
            dados.append({
                "nome": aluno.nome,
                "idade": aluno.idade,
                "matricula": aluno.matricula,
                "nota1": aluno.nota1,
                "nota2": aluno.nota2,
                "nota3": aluno.nota3
            })

        with open("alunos.json", "w") as arquivo:
            json.dump(dados, arquivo, indent=4)

    def carregar_dados(self):
        try:
            with open("alunos.json", "r") as arquivo:
                dados = json.load(arquivo)

                for item in dados:
                    aluno = Aluno(
                        item["nome"],
                        item["idade"],
                        item["matricula"],
                        item["nota1"],
                        item["nota2"],
                        item["nota3"]
                    )
                    self.alunos.append(aluno)

        except FileNotFoundError:
            pass 

    def adicionar_aluno(self, aluno):
        self.alunos.append(aluno)
        self.salvar_dados()

    def listar_alunos(self):
        if not self.alunos:
            print("Nenhum aluno cadastrado.")
        else:
            for aluno in self.alunos:
                print(aluno)

    def buscar_por_matricula(self, matricula):
        for aluno in self.alunos:
            if aluno.matricula == matricula:
                return aluno
        return None

    def remover_aluno(self, matricula):
        for aluno in self.alunos:
            if aluno.matricula == matricula:
                self.alunos.remove(aluno)
                self.salvar_dados()
                return True
        return False

    def media_turma(self):
        if not self.alunos:
            return None

        soma = 0
        for aluno in self.alunos:
            soma += aluno.media()

        return soma / len(self.alunos)


cadastro = Cadastro()

while True:
    print("\n===== SISTEMA DE CADASTRO DE ALUNOS =====")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Buscar aluno por matrícula")
    print("4 - Calcular média e status de um aluno")
    print("5 - Calcular média da turma")
    print("6 - Remover aluno")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        matricula = input("Matrícula: ")

        nota1 = float(input("Nota da prova 1: "))
        nota2 = float(input("Nota da prova 2: "))
        nota3 = float(input("Nota da prova 3: "))

        aluno = Aluno(nome, idade, matricula, nota1, nota2, nota3)
        cadastro.adicionar_aluno(aluno)
        print("Aluno cadastrado com sucesso!")

    elif opcao == "2":
        cadastro.listar_alunos()

    elif opcao == "3":
        matricula = input("Digite a matrícula: ")
        aluno = cadastro.buscar_por_matricula(matricula)

        if aluno:
            print("\nAluno encontrado:")
            print(aluno)
        else:
            print("Aluno não encontrado.")

    elif opcao == "4":
        matricula = input("Digite a matrícula do aluno: ")
        aluno = cadastro.buscar_por_matricula(matricula)

        if aluno:
            print(f"Média final: {aluno.media():.2f}")
            print("Status:", aluno.status())
        else:
            print("Aluno não encontrado.")

    elif opcao == "5":
        media_turma = cadastro.media_turma()
        if media_turma is None:
            print("Nenhum aluno cadastrado.")
        else:
            print(f"Média geral da turma: {media_turma:.2f}")

    elif opcao == "6":
        matricula = input("Digite a matrícula do aluno a remover: ")
        if cadastro.remover_aluno(matricula):
            print("Aluno removido com sucesso!")
        else:
            print("Aluno não encontrado.")

    elif opcao == "0":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida. Tente novamente.")
