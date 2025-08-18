import matplotlib.pyplot as plt
class empregados:
    def __init__(self,cpf, nome , salario, projeto_mes , faltas):
        self.cpf = cpf
        self.nome = nome
        self.salario=salario
        self.projeto_mes= projeto_mes
        self.faltas = faltas

    def calcular_produtividade(self, max_projeto, max_faltas, max_salario, peso_projeto=0.7, peso_faltas=0.3):
            projeto_norm = (self.projeto_mes / max_projeto) if max_projeto > 0 else 0.0
            faltas_norm = (self.faltas / max_faltas) if max_faltas > 0 else 0.0
            salario_norm = (self.salario / max_salario) if max_salario > 0 else 0.0
            # score bruto , desempenho...
            bruto = (peso_projeto * projeto_norm) - (peso_faltas * faltas_norm)

            eps = 1e-9
            eficiencia = bruto / (salario_norm + 0.1 + eps)

            self.score_bruto = bruto
            self.score_eficiencia = eficiencia
            return bruto, eficiencia
funcionarios=[]
cpfs_usados= set()


def cadastrar_varios(max_itens=2):
    while len(funcionarios) < max_itens:
        idx = len(funcionarios) + 1
        print(f"\n--- Cadastro do funcionário {idx}/{max_itens} ---")

        # 1) Nome
        nome = input("Digite o nome do funcionario: ").strip()

        # 2) CPF único
        while True:
            cpf = input("Digite o CPF: ").strip()
            if cpf in cpfs_usados:
                print("CPF já cadastrado. Tente outro.")
                continue
            break

        # 3) Salário (float > 0)
        while True:
            try:
                salario = float(input("Qual valor ele(a) recebe?: "))
                if salario <= 0:
                    print("Digite um valor maior que zero.")
                    continue
                break
            except ValueError:
                print("Use número válido (ex.: 2500.50).")

        # 4) Projetos do mês (int >= 0)
        while True:
            try:
                projeto_mes = int(input("Quantos Projetos concluídos no mês: "))
                if projeto_mes < 0:
                    print("Digite um valor maior ou igual a zero.")
                    continue
                break
            except ValueError:
                print("Use número inteiro (ex.: 3).")

        # 5) Faltas (int >= 0)
        while True:
            try:
                faltas = int(input("Quants Faltas no mês: "))
                if faltas < 0:
                    print("Digite um valor maior ou igual a zero.")
                    continue
                break
            except ValueError:
                print("Use número inteiro (ex.: 0).")

        # 6) Cria e adiciona ESTE funcionário
        f = empregados(cpf=cpf, nome=nome, salario=salario, projeto_mes=projeto_mes, faltas=faltas)
        funcionarios.append(f)
        cpfs_usados.add(cpf)


def calcular_scores(funcionarios_lista):
    if not funcionarios_lista:
        return
    max_projeto = max(f.projeto_mes for f in funcionarios_lista)
    max_faltas = max(f.faltas for f in funcionarios_lista)
    max_salario = max(f.salario for f in funcionarios_lista)

    for f in funcionarios_lista:
         f.calcular_produtividade (max_projeto, max_faltas ,max_salario)
    print("scxores calculados:",
           [(f.nome , round(getattr(f,'score_bruto', None)or 0, 3))for f in funcionarios_lista])



def grafico_eficiencia(funcionarios_lista , top_n =2):
    ordenados = sorted(funcionarios_lista , key=lambda f: getattr(f,"score_bruto", 0 ), reverse=True)

    if top_n :
      ordenados = ordenados [:top_n]

    nomes = [f.nome for f in ordenados]
    vals = [getattr(f,"score_eficiencia", 0) for f in ordenados]

    if not nomes:
     print("sem dados para plotar (eficiência).")
     return

    import matplotlib.pyplot as plt
    plt.figure(figsize=(10,5))
    plt.bar(nomes , vals)
    plt.title("Eficiência por salario")
    plt.ylabel("score_efiência")
    plt.xticks(rotation=45 , ha="right")
    plt.show()

def grafico_salario_vs_bruto(funcionarios_lista):
    x = [f.salario for f in funcionarios_lista]
    y = [getattr(f,"score_bruto", 0.0) for f in funcionarios_lista]
    labels=[f.nome for f in funcionarios_lista]

    if not x:
          print("sem dados para plotar(slario vs bruto ")
          return

    plt.figure(figsize=(10,5))
    plt.scatter(x,y)
    for xi , yi ,lab in zip(x,y , labels):
        plt.annotate(lab, (xi,yi), xytext=(3,3) , textcoords="offset points")
    plt.title("Salário vs  Score bruto")
    plt.xlabel("Salário R$")
    plt.ylabel("Score bruto")
    plt.show()

cadastrar_varios(2)
print(f"\nCadastro concluído: {len(funcionarios)} funcionário(s).")
calcular_scores(funcionarios)
grafico_eficiencia(funcionarios, top_n=2)
grafico_salario_vs_bruto(funcionarios)




