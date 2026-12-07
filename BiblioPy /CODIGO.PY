# ============================================================
# BIBLIOPY - SISTEMA DE GERENCIAMENTO DE BIBLIOTECA
# Desafio 2 - Logica de Programacao - Tema 2 (Etapas 1 e 2)
#
# Requisitos implementados:
# - Cadastro, listagem, alteracao e exclusao de livros e usuarios;
# - Emprestimos e devolucoes;
# - Consulta da situacao de um livro e resumo da biblioteca;
# - Matriz de movimentacao (usuarios x livros);
# - Analise estatistica e ranking de livros;
# - Busca recursiva de livro e soma recursiva de emprestimos;
# - Relatorio consolidado.
#
# Os dados ficam na memoria enquanto o programa estiver aberto.
# Requer Python 3.10 ou superior (match/case).
# ============================================================

# -------------------- DADOS DO SISTEMA --------------------

livros = []       # Lista de dicionarios: um dicionario para cada livro.
usuarios = []     # Lista de dicionarios: um dicionario para cada usuario.
emprestimos = []  # Historico: cada registro permanece aqui, mesmo apos devolucao.


# -------------------- FUNCOES AUXILIARES --------------------

def ler_inteiro(mensagem):
    """Le um numero inteiro, repetindo a pergunta se a entrada for invalida."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um numero inteiro valido.")


def ler_texto(mensagem):
    """Le um texto obrigatorio, sem aceitar campo vazio."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Este campo nao pode ficar vazio.")


def buscar_livro(codigo):
    """Retorna o livro com o codigo informado ou None se nao existir."""
    for livro in livros:
        if livro["codigo"] == codigo:
            return livro
    return None


def buscar_usuario(codigo):
    """Retorna o usuario com o codigo informado ou None se nao existir."""
    for usuario in usuarios:
        if usuario["codigo"] == codigo:
            return usuario
    return None


def possui_emprestimo_ativo(tipo, codigo):
    """
    Verifica se existe emprestimo ativo relacionado ao codigo.
    tipo deve ser 'livro' ou 'usuario'.
    """
    for emprestimo in emprestimos:
        if emprestimo["ativo"]:
            if tipo == "livro" and emprestimo["codigo_livro"] == codigo:
                return True
            if tipo == "usuario" and emprestimo["codigo_usuario"] == codigo:
                return True
    return False


def total_emprestimos_livro(codigo_livro):
    """Conta todos os emprestimos historicos feitos de um livro."""
    total = 0
    for emprestimo in emprestimos:
        if emprestimo["codigo_livro"] == codigo_livro:
            total += 1
    return total


def total_emprestimos_usuario(codigo_usuario):
    """Conta todos os emprestimos historicos feitos por um usuario."""
    total = 0
    for emprestimo in emprestimos:
        if emprestimo["codigo_usuario"] == codigo_usuario:
            total += 1
    return total


# -------------------- MENU PRINCIPAL --------------------

def exibir_menu():
    """Mostra as opcoes da Etapa 1 e da Etapa 2."""
    print("\n" + "=" * 48)
    print("                    BIBLIOPY")
    print("          SISTEMA DE GERENCIAMENTO")
    print("=" * 48)
    print("1  - Cadastrar livro")
    print("2  - Cadastrar usuario")
    print("3  - Listar livros")
    print("4  - Listar usuarios")
    print("5  - Realizar emprestimo")
    print("6  - Realizar devolucao")
    print("7  - Consultar situacao de um livro")
    print("8  - Consultar resumo da biblioteca")
    print("9  - Alterar cadastro de livro")
    print("10 - Alterar cadastro de usuario")
    print("11 - Excluir livro")
    print("12 - Excluir usuario")
    print("13 - Visualizar matriz de movimentacao")
    print("14 - Consultar analise estatistica")
    print("15 - Consultar ranking de livros")
    print("16 - Realizar busca recursiva")
    print("17 - Consultar soma recursiva de emprestimos")
    print("18 - Gerar relatorio consolidado")
    print("0  - Encerrar aplicacao")
    print("=" * 48)


# -------------------- ETAPA 1: CADASTROS --------------------

def cadastrar_livro():
    """Cadastra um livro, validando codigo unico e quantidade positiva."""
    print("\n--- CADASTRO DE LIVRO ---")
    codigo = ler_inteiro("Codigo do livro: ")

    if buscar_livro(codigo) is not None:
        print("Ja existe um livro com esse codigo.")
        return

    titulo = ler_texto("Titulo: ")
    autor = ler_texto("Autor: ")
    categoria = ler_texto("Categoria: ")

    while True:
        quantidade = ler_inteiro("Quantidade total de exemplares: ")
        if quantidade > 0:
            break
        print("A quantidade deve ser maior que zero.")

    livros.append({
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "categoria": categoria,
        "quantidade_total": quantidade,
        "disponiveis": quantidade
    })
    print("Livro cadastrado com sucesso!")


def cadastrar_usuario():
    """Cadastra usuario com codigo unico e tipo permitido."""
    print("\n--- CADASTRO DE USUARIO ---")
    codigo = ler_inteiro("Codigo do usuario: ")

    if buscar_usuario(codigo) is not None:
        print("Ja existe um usuario com esse codigo.")
        return

    nome = ler_texto("Nome completo: ")

    while True:
        tipo = input("Tipo (estudante, professor ou funcionario): ").strip().lower()
        if tipo in ["estudante", "professor", "funcionario"]:
            break
        print("Tipo invalido.")

    curso_setor = ler_texto("Curso ou setor: ")

    usuarios.append({
        "codigo": codigo,
        "nome": nome,
        "tipo": tipo,
        "curso_setor": curso_setor,
        "emprestimos_realizados": 0
    })
    print("Usuario cadastrado com sucesso!")


def listar_livros():
    """Exibe todos os livros e suas quantidades."""
    print("\n--- LIVROS CADASTRADOS ---")
    if not livros:
        print("Nenhum livro cadastrado.")
        return

    for livro in livros:
        print("-" * 42)
        print("Codigo:", livro["codigo"])
        print("Titulo:", livro["titulo"])
        print("Autor:", livro["autor"])
        print("Categoria:", livro["categoria"])
        print("Quantidade total:", livro["quantidade_total"])
        print("Disponiveis:", livro["disponiveis"])


def listar_usuarios():
    """Exibe todos os usuarios cadastrados."""
    print("\n--- USUARIOS CADASTRADOS ---")
    if not usuarios:
        print("Nenhum usuario cadastrado.")
        return

    for usuario in usuarios:
        print("-" * 42)
        print("Codigo:", usuario["codigo"])
        print("Nome:", usuario["nome"])
        print("Tipo:", usuario["tipo"])
        print("Curso/setor:", usuario["curso_setor"])
        print("Emprestimos realizados:", usuario["emprestimos_realizados"])


# -------------------- ETAPA 1: EMPRESTIMOS E DEVOLUCOES --------------------

def realizar_emprestimo():
    """Registra emprestimo ativo e reduz os exemplares disponiveis."""
    print("\n--- REALIZAR EMPRESTIMO ---")
    codigo_usuario = ler_inteiro("Codigo do usuario: ")
    usuario = buscar_usuario(codigo_usuario)

    if usuario is None:
        print("Usuario nao encontrado.")
        return

    codigo_livro = ler_inteiro("Codigo do livro: ")
    livro = buscar_livro(codigo_livro)

    if livro is None:
        print("Livro nao encontrado.")
        return

    if livro["disponiveis"] <= 0:
        print("Nao ha exemplares disponiveis.")
        return

    while True:
        dias = ler_inteiro("Quantidade de dias do emprestimo: ")
        if dias > 0:
            break
        print("A quantidade de dias deve ser positiva.")

    emprestimos.append({
        "codigo_usuario": codigo_usuario,
        "codigo_livro": codigo_livro,
        "dias": dias,
        "ativo": True
    })

    livro["disponiveis"] -= 1
    usuario["emprestimos_realizados"] += 1
    print("Emprestimo realizado com sucesso!")


def realizar_devolucao():
    """Encerra um emprestimo ativo e devolve uma unidade ao acervo."""
    print("\n--- REALIZAR DEVOLUCAO ---")
    codigo_usuario = ler_inteiro("Codigo do usuario: ")
    codigo_livro = ler_inteiro("Codigo do livro: ")

    for emprestimo in emprestimos:
        if (emprestimo["codigo_usuario"] == codigo_usuario
                and emprestimo["codigo_livro"] == codigo_livro
                and emprestimo["ativo"]):
            emprestimo["ativo"] = False
            livro = buscar_livro(codigo_livro)
            if livro is not None:
                livro["disponiveis"] += 1
            print("Devolucao registrada com sucesso!")
            return

    print("Nao foi encontrado emprestimo ativo para esses codigos.")


def consultar_livro():
    """Mostra os dados do livro e quantos exemplares estao emprestados."""
    codigo = ler_inteiro("\nCodigo do livro: ")
    livro = buscar_livro(codigo)

    if livro is None:
        print("Livro nao encontrado.")
        return

    emprestados = livro["quantidade_total"] - livro["disponiveis"]
    print("\nCodigo:", livro["codigo"])
    print("Titulo:", livro["titulo"])
    print("Autor:", livro["autor"])
    print("Categoria:", livro["categoria"])
    print("Total de exemplares:", livro["quantidade_total"])
    print("Disponiveis:", livro["disponiveis"])
    print("Emprestados:", emprestados)


def resumo_biblioteca():
    """Apresenta os totais basicos solicitados na primeira etapa."""
    ativos = 0
    disponiveis = 0
    total_exemplares = 0

    for emprestimo in emprestimos:
        if emprestimo["ativo"]:
            ativos += 1

    for livro in livros:
        disponiveis += livro["disponiveis"]
        total_exemplares += livro["quantidade_total"]

    print("\n--- RESUMO DA BIBLIOTECA ---")
    print("Livros cadastrados:", len(livros))
    print("Usuarios cadastrados:", len(usuarios))
    print("Emprestimos ativos:", ativos)
    print("Exemplares disponiveis:", disponiveis)
    print("Exemplares emprestados:", total_exemplares - disponiveis)


# -------------------- ETAPA 2: ALTERACAO DE CADASTROS --------------------

def alterar_livro():
    """Altera dados de um livro, mantendo seu codigo identificador."""
    codigo = ler_inteiro("\nCodigo do livro que deseja alterar: ")
    livro = buscar_livro(codigo)

    if livro is None:
        print("Livro nao encontrado.")
        return

    print("Deixe o campo vazio para manter o valor atual.")
    novo = input("Novo titulo [" + livro["titulo"] + "]: ").strip()
    if novo:
        livro["titulo"] = novo

    novo = input("Novo autor [" + livro["autor"] + "]: ").strip()
    if novo:
        livro["autor"] = novo

    novo = input("Nova categoria [" + livro["categoria"] + "]: ").strip()
    if novo:
        livro["categoria"] = novo

    # A quantidade total nao pode ficar abaixo do numero ja emprestado.
    while True:
        entrada = input("Nova quantidade total [" +
                        str(livro["quantidade_total"]) + "]: ").strip()
        if entrada == "":
            break
        try:
            quantidade = int(entrada)
            emprestados = livro["quantidade_total"] - livro["disponiveis"]
            if quantidade >= emprestados and quantidade > 0:
                livro["quantidade_total"] = quantidade
                livro["disponiveis"] = quantidade - emprestados
                break
            print("A quantidade deve ser positiva e nao menor que os exemplares emprestados.")
        except ValueError:
            print("Digite um numero inteiro valido.")

    print("Cadastro do livro atualizado. O codigo foi mantido.")


def alterar_usuario():
    """Altera dados do usuario, sem permitir mudar seu codigo."""
    codigo = ler_inteiro("\nCodigo do usuario que deseja alterar: ")
    usuario = buscar_usuario(codigo)

    if usuario is None:
        print("Usuario nao encontrado.")
        return

    print("Deixe o campo vazio para manter o valor atual.")
    novo = input("Novo nome [" + usuario["nome"] + "]: ").strip()
    if novo:
        usuario["nome"] = novo

    novo_tipo = input("Novo tipo [" + usuario["tipo"] + "]: ").strip().lower()
    if novo_tipo:
        if novo_tipo in ["estudante", "professor", "funcionario"]:
            usuario["tipo"] = novo_tipo
        else:
            print("Tipo invalido; o tipo anterior foi mantido.")

    novo = input("Novo curso/setor [" + usuario["curso_setor"] + "]: ").strip()
    if novo:
        usuario["curso_setor"] = novo

    print("Cadastro do usuario atualizado. O codigo foi mantido.")


# -------------------- ETAPA 2: EXCLUSAO DE CADASTROS --------------------

def excluir_livro():
    """Exclui livro somente se nao houver emprestimo ativo e apos confirmacao."""
    codigo = ler_inteiro("\nCodigo do livro que deseja excluir: ")
    livro = buscar_livro(codigo)

    if livro is None:
        print("Livro nao encontrado.")
        return

    if possui_emprestimo_ativo("livro", codigo):
        print("Exclusao impedida: este livro possui emprestimo ativo.")
        return

    confirmacao = input("Confirma a exclusao de '" + livro["titulo"] + "'? (S/N): ").strip().upper()
    if confirmacao == "S":
        livros.remove(livro)
        print("Livro excluido.")
    else:
        print("Exclusao cancelada.")


def excluir_usuario():
    """Exclui usuario somente se nao houver emprestimo ativo e apos confirmacao."""
    codigo = ler_inteiro("\nCodigo do usuario que deseja excluir: ")
    usuario = buscar_usuario(codigo)

    if usuario is None:
        print("Usuario nao encontrado.")
        return

    if possui_emprestimo_ativo("usuario", codigo):
        print("Exclusao impedida: este usuario possui emprestimo ativo.")
        return

    confirmacao = input("Confirma a exclusao de '" + usuario["nome"] + "'? (S/N): ").strip().upper()
    if confirmacao == "S":
        usuarios.remove(usuario)
        print("Usuario excluido.")
    else:
        print("Exclusao cancelada.")


# -------------------- ETAPA 2: MATRIZ DE MOVIMENTACAO --------------------

def construir_matriz():
    """
    Cria matriz de historico de emprestimos.
    Cada linha corresponde a um usuario e cada coluna a um livro.
    """
    matriz = []

    for usuario in usuarios:
        linha = []
        for livro in livros:
            quantidade = 0
            for emprestimo in emprestimos:
                if (emprestimo["codigo_usuario"] == usuario["codigo"]
                        and emprestimo["codigo_livro"] == livro["codigo"]):
                    quantidade += 1
            linha.append(quantidade)
        matriz.append(linha)

    return matriz


def visualizar_matriz():
    """Exibe matriz, total por usuario (linha) e total por livro (coluna)."""
    print("\n--- MATRIZ DE MOVIMENTACAO ---")

    if not usuarios or not livros:
        print("Cadastre pelo menos um usuario e um livro para visualizar a matriz.")
        return

    matriz = construir_matriz()

    print("Usuario".ljust(22), end="")
    for livro in livros:
        print(livro["titulo"][:12].ljust(14), end="")
    print("Total")

    totais_colunas = [0] * len(livros)

    for i in range(len(usuarios)):
        print(usuarios[i]["nome"][:20].ljust(22), end="")
        total_linha = 0

        for j in range(len(livros)):
            valor = matriz[i][j]
            print(str(valor).ljust(14), end="")
            total_linha += valor
            totais_colunas[j] += valor

        print(total_linha)

    print("Total por livro".ljust(22), end="")
    for total in totais_colunas:
        print(str(total).ljust(14), end="")
    print()


# -------------------- ETAPA 2: FUNCOES RECURSIVAS --------------------

def buscar_livro_recursivo(lista_livros, codigo, indice):
    """
    Procura um livro sem usar for ou while.
    Caso-base: chegou ao final da lista.
    Chamada recursiva: verifica a proxima posicao.
    """
    if indice >= len(lista_livros):
        return None

    if lista_livros[indice]["codigo"] == codigo:
        return lista_livros[indice]

    return buscar_livro_recursivo(lista_livros, codigo, indice + 1)


def somar_emprestimos_recursivo(lista_numeros):
    """
    Soma uma lista numerica por recursividade.
    Caso-base: lista vazia, cuja soma e zero.
    Chamada recursiva: primeiro valor + soma do restante.
    """
    if len(lista_numeros) == 0:
        return 0

    return lista_numeros[0] + somar_emprestimos_recursivo(lista_numeros[1:])


def realizar_busca_recursiva():
    """Solicita codigo e consulta o livro usando a funcao recursiva."""
    codigo = ler_inteiro("\nCodigo do livro para busca recursiva: ")
    livro = buscar_livro_recursivo(livros, codigo, 0)

    if livro is None:
        print("A busca recursiva nao encontrou esse livro (retorno None).")
    else:
        print("Livro encontrado:", livro["titulo"])
        print("Autor:", livro["autor"])
        print("Codigo:", livro["codigo"])


def consultar_soma_recursiva():
    """Usa a soma recursiva para somar emprestimos por usuario."""
    quantidades = []
    for usuario in usuarios:
        quantidades.append(total_emprestimos_usuario(usuario["codigo"]))

    resultado = somar_emprestimos_recursivo(quantidades)
    print("\nSoma recursiva dos emprestimos por usuario:", resultado)


# -------------------- ETAPA 2: ANALISE ESTATISTICA --------------------

def consultar_analise_estatistica():
    """Apresenta indicadores estatisticos e trata a ausencia de emprestimos."""
    total_emprestimos = somar_emprestimos_recursivo(
        [total_emprestimos_livro(livro["codigo"]) for livro in livros]
    )

    print("\n--- ANALISE ESTATISTICA ---")
    print("Total de emprestimos realizados:", total_emprestimos)

    if usuarios:
        media_usuario = total_emprestimos / len(usuarios)
        print("Media de emprestimos por usuario:", round(media_usuario, 2))
    else:
        print("Media por usuario: nao ha usuarios cadastrados.")

    if livros:
        media_livro = total_emprestimos / len(livros)
        print("Media de emprestimos por livro:", round(media_livro, 2))
    else:
        print("Media por livro: nao ha livros cadastrados.")

    livros_com_emprestimo = []
    for livro in livros:
        quantidade = total_emprestimos_livro(livro["codigo"])
        if quantidade > 0:
            livros_com_emprestimo.append((livro, quantidade))

    if total_emprestimos == 0:
        print("Ainda nao existem emprestimos registrados.")
    else:
        mais = sorted(livros_com_emprestimo,
                      key=lambda item: (-item[1], item[0]["titulo"].lower()))[0]
        menos = sorted(livros_com_emprestimo,
                       key=lambda item: (item[1], item[0]["titulo"].lower()))[0]
        print("Livro mais emprestado:", mais[0]["titulo"], "-", mais[1], "emprestimo(s)")
        print("Livro menos emprestado (com ao menos um):",
              menos[0]["titulo"], "-", menos[1], "emprestimo(s)")

        usuario_mais = sorted(
            usuarios,
            key=lambda u: (-total_emprestimos_usuario(u["codigo"]), u["nome"].lower())
        )[0]
        print("Usuario que mais realizou emprestimos:",
              usuario_mais["nome"], "-", total_emprestimos_usuario(usuario_mais["codigo"]))

    total_exemplares = 0
    disponiveis = 0
    for livro in livros:
        total_exemplares += livro["quantidade_total"]
        disponiveis += livro["disponiveis"]

    emprestados = total_exemplares - disponiveis
    if total_exemplares > 0:
        print("Percentual de exemplares disponiveis:",
              round(disponiveis / total_exemplares * 100, 2), "%")
        print("Percentual de exemplares emprestados:",
              round(emprestados / total_exemplares * 100, 2), "%")
    else:
        print("Percentuais do acervo: nao ha exemplares cadastrados.")


# -------------------- ETAPA 2: RANKING DE LIVROS --------------------

def consultar_ranking():
    """Gera ranking dinamico: maior quantidade primeiro, titulo em ordem alfabetica."""
    print("\n--- RANKING DE LIVROS MAIS EMPRESTADOS ---")

    if not livros:
        print("Nenhum livro cadastrado.")
        return

    ranking = []
    for livro in livros:
        quantidade = total_emprestimos_livro(livro["codigo"])
        ranking.append((livro, quantidade))

    # sorted cria uma nova lista; nao altera a ordem da lista original de livros.
    ranking_ordenado = sorted(
        ranking,
        key=lambda item: (-item[1], item[0]["titulo"].lower())
    )

    for posicao, item in enumerate(ranking_ordenado, start=1):
        livro, quantidade = item
        print(posicao, "-", "Codigo:", livro["codigo"],
              "| Titulo:", livro["titulo"],
              "| Autor:", livro["autor"],
              "| Emprestimos:", quantidade)


# -------------------- ETAPA 2: RELATORIO CONSOLIDADO --------------------

def relatorio_consolidado():
    """Apresenta os indicadores finais solicitados no requisito 15."""
    print("\n--- RELATORIO CONSOLIDADO ---")

    total_ativos = 0
    total_devolucoes = 0
    for emprestimo in emprestimos:
        if emprestimo["ativo"]:
            total_ativos += 1
        else:
            total_devolucoes += 1

    total_realizados = len(emprestimos)

    print("Total de livros cadastrados:", len(livros))
    print("Total de usuarios cadastrados:", len(usuarios))
    print("Total de emprestimos realizados:", total_realizados)
    print("Total de emprestimos ativos:", total_ativos)
    print("Total de devolucoes realizadas:", total_devolucoes)

    if livros:
        livro_mais = sorted(
            livros,
            key=lambda l: (-total_emprestimos_livro(l["codigo"]), l["titulo"].lower())
        )[0]
        print("Livro mais emprestado:", livro_mais["titulo"],
              "-", total_emprestimos_livro(livro_mais["codigo"]), "emprestimo(s)")
    else:
        print("Livro mais emprestado: nao ha livros cadastrados.")

    if usuarios:
        usuario_mais = sorted(
            usuarios,
            key=lambda u: (-total_emprestimos_usuario(u["codigo"]), u["nome"].lower())
        )[0]
        print("Usuario que mais utilizou a biblioteca:", usuario_mais["nome"],
              "-", total_emprestimos_usuario(usuario_mais["codigo"]), "emprestimo(s)")
    else:
        print("Usuario que mais utilizou: nao ha usuarios cadastrados.")

    # Conta quantos livros cadastrados existem em cada categoria.
    categorias = {}
    for livro in livros:
        categoria = livro["categoria"]
        if categoria not in categorias:
            categorias[categoria] = 0
        categorias[categoria] += 1

    if categorias:
        maior_categoria = sorted(
            categorias.items(), key=lambda item: (-item[1], item[0].lower())
        )[0]
        print("Categoria com maior quantidade de livros:",
              maior_categoria[0], "-", maior_categoria[1], "livro(s)")
        print("Quantidade de livros por categoria:")
        for categoria, quantidade in sorted(categorias.items()):
            print("-", categoria + ":", quantidade)
    else:
        print("Nao ha categorias cadastradas.")

    total_exemplares = 0
    disponiveis = 0
    for livro in livros:
        total_exemplares += livro["quantidade_total"]
        disponiveis += livro["disponiveis"]

    if total_exemplares > 0:
        percentual_utilizacao = (
            (total_exemplares - disponiveis) / total_exemplares
        ) * 100
        print("Percentual de utilizacao atual do acervo:",
              round(percentual_utilizacao, 2), "%")
    else:
        print("Percentual de utilizacao: nao ha exemplares cadastrados.")


# -------------------- PROGRAMA PRINCIPAL --------------------

def main():
    """Mantem o menu ativo e chama a funcao correspondente a opcao escolhida."""
    while True:
        exibir_menu()
        opcao = ler_inteiro("Informe a opcao desejada: ")

        # Match/case realiza a selecao multipla exigida no enunciado.
        match opcao:
            case 1:
                cadastrar_livro()
            case 2:
                cadastrar_usuario()
            case 3:
                listar_livros()
            case 4:
                listar_usuarios()
            case 5:
                realizar_emprestimo()
            case 6:
                realizar_devolucao()
            case 7:
                consultar_livro()
            case 8:
                resumo_biblioteca()
            case 9:
                alterar_livro()
            case 10:
                alterar_usuario()
            case 11:
                excluir_livro()
            case 12:
                excluir_usuario()
            case 13:
                visualizar_matriz()
            case 14:
                consultar_analise_estatistica()
            case 15:
                consultar_ranking()
            case 16:
                realizar_busca_recursiva()
            case 17:
                consultar_soma_recursiva()
            case 18:
                relatorio_consolidado()
            case 0:
                print("\nBiblioPy encerrado. Ate mais!")
                break
            case _:
                print("Opcao invalida. Escolha uma opcao do menu.")


# Executa o programa somente quando este arquivo e iniciado diretamente.
if __name__ == "__main__":
    main()
