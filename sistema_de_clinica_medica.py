class Paciente:
    def __init__(self, nome, idade, telefone):
        self.nome = nome
        self.idade = idade
        self.telefone = telefone

    def __str__(self):
        return f"Nome: {self.nome} | Idade: {self.idade} | Tel: {self.telefone}"


class Clinica:
    def __init__(self):
        self.pacientes = []

    def cadastrar_paciente(self):
        try:
            nome = input("Nome do paciente: ").strip()
            if not nome:
                print("Por favor, insira um nome válido.\n")
                return

            idade = int(input("Idade: "))
            if idade <= 0:
                print("Por favor, insira uma idade válida.\n")
                return

            telefone = input("Telefone: ").strip()
            if not telefone:
                print("Telefone não pode ser vazio.\n")
                return

            paciente = Paciente(nome, idade, telefone)
            self.pacientes.append(paciente)

            print("Paciente cadastrado com sucesso!\n")

        except ValueError:
            print("Idade deve ser um número válido.\n")

    def ver_estatisticas(self):
        if not self.pacientes:
            print("Nenhum paciente cadastrado ainda.\n")
            return

        total = len(self.pacientes)
        soma_idades = sum(p.idade for p in self.pacientes)
        media = soma_idades / total

        mais_novo = min(self.pacientes, key=lambda p: p.idade)
        mais_velho = max(self.pacientes, key=lambda p: p.idade)

        print("\Relatório:")
        print(f"Total de pacientes: {total}")
        print(f"Idade média: {media:.2f}")
        print(f"Mais novo: {mais_novo.nome} ({mais_novo.idade} anos)")
        print(f"Mais velho: {mais_velho.nome} ({mais_velho.idade} anos)\n")

    def buscar_paciente(self):
        nome_busca = input("Digite o nome para busca: ").strip().lower()

        encontrados = [
            p for p in self.pacientes if nome_busca in p.nome.lower()
        ]

        if encontrados:
            print("\nPacientes encontrados:")
            for p in encontrados:
                print(p)
            print()
        else:
            print("Nenhum paciente encontrado.\n")

    def listar_pacientes(self):
        if not self.pacientes:
            print("Nenhum paciente cadastrado ainda.\n")
            return

        print("\nLista de Pacientes:")
        for i, paciente in enumerate(self.pacientes, start=1):
            print(f"{i}. {paciente}")
        print()


class Sistema:
    def __init__(self):
        self.clinica = Clinica()

    def executar(self):
        while True:
            print("=== SISTEMA CLÍNICA VIDA+ ===")
            print("1. Cadastrar paciente")
            print("2. Ver estatísticas")
            print("3. Buscar paciente")
            print("4. Listar todos os pacientes")
            print("5. Sair")

            opcao = input("Escolha uma opção: ").strip()
            print()

            if opcao == "1":
                self.clinica.cadastrar_paciente()
            elif opcao == "2":
                self.clinica.ver_estatisticas()
            elif opcao == "3":
                self.clinica.buscar_paciente()
            elif opcao == "4":
                self.clinica.listar_pacientes()
            elif opcao == "5":
                print("Sistema encerrado.")
                break
            else:
                print("Opção inválida, tente novamente.\n")


if __name__ == "__main__":
    sistema = Sistema()
    sistema.executar()