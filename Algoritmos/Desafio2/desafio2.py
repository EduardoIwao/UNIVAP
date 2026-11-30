"""
SIGA-Python - Sistema Integrado de Gestão Acadêmica
Desafio 2 - Lógica de Programação - Tema 1 (Etapas 1 e 2)

Aplicação de interface textual que gerencia estudantes, notas, médias,
situações acadêmicas, matrizes de notas, estatísticas, ranking,
busca recursiva, soma recursiva de médias e relatório consolidado.
Os dados permanecem exclusivamente em memória.

Professor: Andre Olimpio
Aluno: Eduardo Iwao Garcia Reis Kunihiro
Turma: 2UNB
30/11/2026

"""

import os
import platform


# ============================================================
# UTILITÁRIOS BÁSICOS
# ============================================================

def limpar_tela():
    """Limpa o terminal de acordo com o sistema operacional."""
    os.system("cls" if platform.system() == "Windows" else "clear")


def pausar():
    """Pausa a execução aguardando o usuário pressionar ENTER."""
    input("\nPressione ENTER para continuar...")


def ler_inteiro(mensagem):
    """Solicita um inteiro ao usuário, repetindo até a entrada ser válida."""
    while True:
        try:
            return int(input(mensagem).strip())
        except ValueError:
            print(">> Entrada inválida. Digite um número inteiro.")


def ler_float(mensagem):
    """Solicita um float ao usuário, repetindo até a entrada ser válida."""
    while True:
        try:
            return float(input(mensagem).strip().replace(",", "."))
        except ValueError:
            print(">> Entrada inválida. Digite um número.")


# ============================================================
# ESTRUTURAS E OPERAÇÕES BÁSICAS
# ============================================================
# Cada estudante é um dicionário:
# {"matricula": str, "nome": str, "idade": int, "turma": str, "notas": [n1, n2, n3] | []}

def buscar_estudante(estudantes, matricula):
    """Busca convencional (iterativa) por matrícula. Retorna o dicionário ou None."""
    for est in estudantes:
        if est["matricula"] == matricula:
            return est
    return None


def calcular_media(notas):
    """Calcula a média aritmética de uma lista de três notas."""
    return sum(notas) / len(notas)


def classificar_situacao(media):
    """Retorna a situação acadêmica conforme a média informada."""
    if media >= 7.0:
        return "APROVADO"
    elif media >= 5.0:
        return "RECUPERAÇÃO"
    else:
        return "REPROVADO"


def notas_completas(estudante):
    """Indica se o estudante possui as três notas registradas."""
    return len(estudante["notas"]) == 3


def obter_avaliados(estudantes):
    """Retorna lista de estudantes com avaliações completas."""
    return [e for e in estudantes if notas_completas(e)]


# ============================================================
# REQUISITO 02 - CADASTRO
# ============================================================

def cadastrar_estudante(estudantes):
    """Solicita os dados e adiciona um novo estudante à lista."""
    limpar_tela()
    print("=" * 42)
    print("CADASTRO DE ESTUDANTE")
    print("=" * 42)

    matricula = input("Matrícula: ").strip()
    if not matricula:
        print(">> A matrícula não pode ser vazia.")
        return

    if buscar_estudante(estudantes, matricula) is not None:
        print(">> Já existe um estudante com essa matrícula.")
        return

    nome = input("Nome completo: ").strip()
    if not nome:
        print(">> O nome não pode ser vazio.")
        return

    idade = ler_inteiro("Idade: ")
    if idade <= 0:
        print(">> A idade deve ser um inteiro positivo.")
        return

    turma = input("Turma: ").strip()
    if not turma:
        print(">> A turma é obrigatória.")
        return

    estudantes.append({
        "matricula": matricula,
        "nome": nome,
        "idade": idade,
        "turma": turma,
        "notas": []
    })
    print(f">> Estudante '{nome}' cadastrado com sucesso.")


# ============================================================
# REQUISITO 03 - LISTAGEM
# ============================================================

def listar_estudantes(estudantes):
    """Lista todos os estudantes na ordem de cadastro."""
    limpar_tela()
    print("=" * 60)
    print("LISTAGEM DE ESTUDANTES")
    print("=" * 60)

    if not estudantes:
        print(">> Não há estudantes cadastrados.")
        return

    print(f"{'Matrícula':<12}{'Nome':<28}{'Idade':<8}{'Turma':<10}")
    print("-" * 60)
    for e in estudantes:
        print(f"{e['matricula']:<12}{e['nome']:<28}{e['idade']:<8}{e['turma']:<10}")


# ============================================================
# REQUISITO 04 - REGISTRO DE NOTAS
# ============================================================

def registrar_notas(estudantes):
    """Registra ou atualiza as três notas de um estudante."""
    limpar_tela()
    print("=" * 42)
    print("REGISTRO DE NOTAS")
    print("=" * 42)

    matricula = input("Matrícula do estudante: ").strip()
    est = buscar_estudante(estudantes, matricula)
    if est is None:
        print(">> Estudante não encontrado.")
        return

    if notas_completas(est):
        resp = input(">> Estudante já possui notas. Deseja atualizar? (s/n): ").strip().lower()
        if resp != "s":
            print(">> Operação cancelada.")
            return

    novas = []
    for i in range(3):
        while True:
            nota = ler_float(f"Nota {i + 1}: ")
            if 0.0 <= nota <= 10.0:
                novas.append(nota)
                break
            print(">> Nota fora do intervalo permitido (0,0 a 10,0).")

    est["notas"] = novas
    print(">> Notas registradas com sucesso.")


# ============================================================
# REQUISITO 06 - DESEMPENHO INDIVIDUAL
# ============================================================

def consultar_desempenho(estudantes):
    """Exibe o relatório individual do estudante."""
    limpar_tela()
    print("=" * 42)
    print("DESEMPENHO ACADÊMICO")
    print("=" * 42)

    matricula = input("Matrícula do estudante: ").strip()
    est = buscar_estudante(estudantes, matricula)
    if est is None:
        print(">> Matrícula não encontrada.")
        return

    if not notas_completas(est):
        print(">> Estudante ainda não possui as três notas registradas.")
        return

    media = calcular_media(est["notas"])
    print(f"Matrícula: {est['matricula']}")
    print(f"Estudante: {est['nome']}")
    print(f"Turma: {est['turma']}")
    print(f"Nota 1: {est['notas'][0]:.1f}")
    print(f"Nota 2: {est['notas'][1]:.1f}")
    print(f"Nota 3: {est['notas'][2]:.1f}")
    print(f"Média Final: {media:.2f}")
    print(f"Situação: {classificar_situacao(media)}")
    print("=" * 42)


# ============================================================
# REQUISITO 07 - RESUMO DA TURMA
# ============================================================

def resumo_turma(estudantes):
    """Gera indicadores de uma turma específica."""
    limpar_tela()
    print("=" * 42)
    print("RESUMO DA TURMA")
    print("=" * 42)

    turma = input("Informe a turma: ").strip()
    membros = [e for e in estudantes if e["turma"].lower() == turma.lower()]
    if not membros:
        print(">> Nenhum estudante encontrado para essa turma.")
        return

    avaliados = [e for e in membros if notas_completas(e)]
    aprovados = sum(1 for e in avaliados if classificar_situacao(calcular_media(e["notas"])) == "APROVADO")
    recuperacao = sum(1 for e in avaliados if classificar_situacao(calcular_media(e["notas"])) == "RECUPERAÇÃO")
    reprovados = sum(1 for e in avaliados if classificar_situacao(calcular_media(e["notas"])) == "REPROVADO")

    print(f"Turma: {turma}")
    print(f"Total de estudantes: {len(membros)}")
    print(f"Com avaliações completas: {len(avaliados)}")
    print(f"Aprovados: {aprovados}")
    print(f"Em recuperação: {recuperacao}")
    print(f"Reprovados: {reprovados}")

    if avaliados:
        media_geral = sum(calcular_media(e["notas"]) for e in avaliados) / len(avaliados)
        print(f"Média geral da turma: {media_geral:.2f}")
    else:
        print("Média geral da turma: não disponível (sem avaliações completas).")


# ============================================================
# REQUISITO 08 - ALTERAÇÃO E EXCLUSÃO
# ============================================================

def alterar_cadastro(estudantes):
    """Localiza estudante pela matrícula e permite atualizar nome/idade/turma."""
    limpar_tela()
    print("=" * 42)
    print("ALTERAR CADASTRO")
    print("=" * 42)

    matricula = input("Matrícula do estudante: ").strip()
    est = buscar_estudante(estudantes, matricula)
    if est is None:
        print(">> Estudante não encontrado.")
        return

    print(f"Atual -> Nome: {est['nome']} | Idade: {est['idade']} | Turma: {est['turma']}")

    novo_nome = input("Novo nome (ENTER mantém): ").strip()
    if novo_nome:
        est["nome"] = novo_nome

    nova_idade = input("Nova idade (ENTER mantém): ").strip()
    if nova_idade:
        try:
            valor = int(nova_idade)
            if valor <= 0:
                raise ValueError
            est["idade"] = valor
        except ValueError:
            print(">> Idade inválida. Valor original mantido.")

    nova_turma = input("Nova turma (ENTER mantém): ").strip()
    if nova_turma:
        est["turma"] = nova_turma

    print(">> Cadastro atualizado.")


def excluir_estudante(estudantes):
    """Remove o estudante após confirmação, mantendo integridade."""
    limpar_tela()
    print("=" * 42)
    print("EXCLUIR ESTUDANTE")
    print("=" * 42)

    matricula = input("Matrícula do estudante: ").strip()
    est = buscar_estudante(estudantes, matricula)
    if est is None:
        print(">> Estudante não encontrado.")
        return

    print(f"Estudante: {est['nome']} ({est['turma']})")
    resp = input("Confirma exclusão? (s/n): ").strip().lower()
    if resp != "s":
        print(">> Operação cancelada.")
        return

    estudantes.remove(est)
    print(">> Estudante removido (notas associadas eliminadas junto).")


# ============================================================
# REQUISITO 09 - MATRIZ DE NOTAS
# ============================================================

def construir_matriz(estudantes):
    """Constrói a matriz N (linhas = estudantes completos, colunas = 3 notas).
    Retorna (matriz, lista_matriculas_na_ordem)."""
    avaliados = obter_avaliados(estudantes)
    matriz = [list(e["notas"]) for e in avaliados]
    matriculas = [e["matricula"] for e in avaliados]
    return matriz, matriculas


def visualizar_matriz(estudantes):
    """Exibe a matriz de notas, médias por coluna, maior e menor nota por coluna."""
    limpar_tela()
    print("=" * 60)
    print("MATRIZ DE NOTAS")
    print("=" * 60)

    matriz, matriculas = construir_matriz(estudantes)
    if not matriz:
        print(">> Não há estudantes com avaliações completas.")
        return

    # Cabeçalho
    print(f"{'Matrícula':<12}{'N1':>8}{'N2':>8}{'N3':>8}")
    print("-" * 60)
    for i, linha in enumerate(matriz):
        print(f"{matriculas[i]:<12}{linha[0]:>8.1f}{linha[1]:>8.1f}{linha[2]:>8.1f}")

    # Estatísticas por coluna
    print("-" * 60)
    medias_col = []
    maiores_col = []
    menores_col = []
    for c in range(3):
        coluna = [matriz[l][c] for l in range(len(matriz))]
        media = sum(coluna) / len(coluna)
        medias_col.append(media)
        maiores_col.append(max(coluna))
        menores_col.append(min(coluna))

    print(f"{'Média coluna':<12}{medias_col[0]:>8.2f}{medias_col[1]:>8.2f}{medias_col[2]:>8.2f}")
    print(f"{'Maior coluna':<12}{maiores_col[0]:>8.1f}{maiores_col[1]:>8.1f}{maiores_col[2]:>8.1f}")
    print(f"{'Menor coluna':<12}{menores_col[0]:>8.1f}{menores_col[1]:>8.1f}{menores_col[2]:>8.1f}")


# ============================================================
# REQUISITO 12 - BUSCA RECURSIVA
# ============================================================

def buscar_estudante_recursivo(lista_estudantes, matricula, indice=0):
    """Busca recursiva por matrícula.

    Caso-base 1: índice fora do intervalo -> None.
    Caso-base 2: matrícula encontrada     -> retorna o estudante.
    Passo recursivo: chama a si mesma com índice + 1.
    """
    if indice >= len(lista_estudantes):
        return None
    if lista_estudantes[indice]["matricula"] == matricula:
        return lista_estudantes[indice]
    return buscar_estudante_recursivo(lista_estudantes, matricula, indice + 1)


def realizar_busca_recursiva(estudantes):
    """Executa a busca recursiva e compara com a busca convencional."""
    limpar_tela()
    print("=" * 52)
    print("BUSCA RECURSIVA DE ESTUDANTE")
    print("=" * 52)

    matricula = input("Matrícula a buscar: ").strip()

    est_rec = buscar_estudante_recursivo(estudantes, matricula, 0)
    est_conv = buscar_estudante(estudantes, matricula)

    print("\n-- Resultado da busca recursiva --")
    if est_rec:
        print(f"Encontrado: {est_rec['nome']} | Turma: {est_rec['turma']}")
    else:
        print("None (não encontrado)")

    print("-- Resultado da busca convencional --")
    if est_conv:
        print(f"Encontrado: {est_conv['nome']} | Turma: {est_conv['turma']}")
    else:
        print("None (não encontrado)")

    if est_rec == est_conv:
        print("\n>> As duas buscas produziram o mesmo resultado.")
    else:
        print("\n>> Divergência inesperada entre as buscas!")


# ============================================================
# REQUISITO 10 + 13 - ESTATÍSTICA E SOMA RECURSIVA
# ============================================================

def somar_medias_recursivo(lista_medias, indice=0):
    """Soma recursivamente uma lista de médias."""
    if indice >= len(lista_medias):
        return 0.0
    return lista_medias[indice] + somar_medias_recursivo(lista_medias, indice + 1)


def calcular_medias_avaliados(estudantes):
    """Retorna lista de médias finais dos estudantes com três notas."""
    return [calcular_media(e["notas"]) for e in obter_avaliados(estudantes)]


def consultar_analise_estatistica(estudantes):
    """Apresenta os indicadores estatísticos do desempenho acadêmico."""
    limpar_tela()
    print("=" * 52)
    print("ANÁLISE ESTATÍSTICA")
    print("=" * 52)

    medias = calcular_medias_avaliados(estudantes)
    total = len(medias)
    if total == 0:
        print(">> Impossível gerar indicadores: nenhum estudante com avaliações completas.")
        return

    # Uso da soma recursiva (Requisito 13)
    soma = somar_medias_recursivo(medias, 0)
    media_geral = soma / total

    maior = max(medias)
    menor = min(medias)

    avaliados = obter_avaliados(estudantes)
    aprovados = sum(1 for e in avaliados if classificar_situacao(calcular_media(e["notas"])) == "APROVADO")
    recuperacao = sum(1 for e in avaliados if classificar_situacao(calcular_media(e["notas"])) == "RECUPERAÇÃO")
    reprovados = sum(1 for e in avaliados if classificar_situacao(calcular_media(e["notas"])) == "REPROVADO")

    print(f"Média geral:            {media_geral:.2f}")
    print(f"Maior média:            {maior:.2f}")
    print(f"Menor média:            {menor:.2f}")
    print(f"Taxa de aprovação:      {aprovados / total * 100:.2f}%")
    print(f"Taxa de recuperação:    {recuperacao / total * 100:.2f}%")
    print(f"Taxa de reprovação:     {reprovados / total * 100:.2f}%")
    print(f"Desvio entre extremos:  {(maior - menor):.2f}")


def consultar_media_recursiva(estudantes):
    """Demonstra o uso de somar_medias_recursivo() para a média geral."""
    limpar_tela()
    print("=" * 52)
    print("MÉDIA GERAL POR RECURSIVIDADE")
    print("=" * 52)

    medias = calcular_medias_avaliados(estudantes)
    if not medias:
        print(">> Não há médias disponíveis para calcular.")
        return

    soma = somar_medias_recursivo(medias, 0)
    media = soma / len(medias)
    print(f"Quantidade de médias: {len(medias)}")
    print(f"Soma recursiva:       {soma:.2f}")
    print(f"Média geral:          {media:.2f}")


# ============================================================
# REQUISITO 11 - RANKING
# ============================================================

def consultar_ranking(estudantes):
    """Gera ranking decrescente por média, com desempate alfabético."""
    limpar_tela()
    print("=" * 66)
    print("RANKING ACADÊMICO")
    print("=" * 66)

    avaliados = obter_avaliados(estudantes)
    if not avaliados:
        print(">> Não há estudantes com avaliações completas para o ranking.")
        return

    # Cópia para não modificar a lista original
    lista_ord = list(avaliados)
    # Ordenação: média desc, nome asc
    lista_ord.sort(key=lambda e: (-calcular_media(e["notas"]), e["nome"].lower()))

    print(f"{'Pos':<5}{'Matrícula':<12}{'Nome':<26}{'Média':>8}{'Situação':>15}")
    print("-" * 66)
    for pos, e in enumerate(lista_ord, start=1):
        media = calcular_media(e["notas"])
        sit = classificar_situacao(media)
        print(f"{pos:<5}{e['matricula']:<12}{e['nome']:<26}{media:>8.2f}{sit:>15}")


# ============================================================
# REQUISITO 14 - RELATÓRIO CONSOLIDADO
# ============================================================

def relatorio_consolidado(estudantes):
    """Apresenta o relatório final com todos os indicadores institucionais."""
    limpar_tela()
    print("=" * 60)
    print("RELATÓRIO CONSOLIDADO DA INSTITUIÇÃO")
    print("=" * 60)

    if not estudantes:
        print(">> Não há estudantes cadastrados.")
        return

    turmas = {e["turma"] for e in estudantes}
    total = len(estudantes)
    avaliados = obter_avaliados(estudantes)
    pendentes = total - len(avaliados)

    print(f"Turmas cadastradas:            {len(turmas)}")
    print(f"Total de estudantes:           {total}")
    print(f"Com avaliações completas:      {len(avaliados)}")
    print(f"Com avaliações pendentes:      {pendentes}")

    if not avaliados:
        print("Média geral da instituição:    não disponível")
        print("Maior média final:             não disponível")
        print("Menor média final:             não disponível")
        print("Turma com maior média geral:   não disponível")
        return

    medias = [calcular_media(e["notas"]) for e in avaliados]
    media_inst = sum(medias) / len(medias)
    print(f"Média geral da instituição:    {media_inst:.2f}")

    aprovados = sum(1 for m in medias if classificar_situacao(m) == "APROVADO")
    recuperacao = sum(1 for m in medias if classificar_situacao(m) == "RECUPERAÇÃO")
    reprovados = sum(1 for m in medias if classificar_situacao(m) == "REPROVADO")
    print(f"Aprovados:                     {aprovados}")
    print(f"Em recuperação:                {recuperacao}")
    print(f"Reprovados:                    {reprovados}")

    # Maior e menor média (desempate alfabético)
    ordenado = sorted(avaliados, key=lambda e: (-calcular_media(e["notas"]), e["nome"].lower()))
    melhor = ordenado[0]
    pior = ordenado[-1]
    print(f"Maior média final:             {melhor['nome']} ({calcular_media(melhor['notas']):.2f})")
    print(f"Menor média final:             {pior['nome']} ({calcular_media(pior['notas']):.2f})")

    # Melhor turma (média geral por turma, desempate alfabético)
    medias_turma = {}
    for e in avaliados:
        medias_turma.setdefault(e["turma"], []).append(calcular_media(e["notas"]))
    ranking_turmas = []
    for nome_t, lista in medias_turma.items():
        ranking_turmas.append((nome_t, sum(lista) / len(lista)))
    ranking_turmas.sort(key=lambda x: (-x[1], x[0].lower()))
    melhor_turma = ranking_turmas[0]
    print(f"Turma com maior média geral:   {melhor_turma[0]} ({melhor_turma[1]:.2f})")


# ============================================================
# MENU PRINCIPAL (Requisito 15)
# ============================================================

def exibir_menu():
    """Mostra o menu principal."""
    print()
    print("=" * 42)
    print("            SIGA-PYTHON")
    print("=" * 42)
    print("1  - Cadastrar estudante")
    print("2  - Listar estudantes")
    print("3  - Registrar notas")
    print("4  - Consultar desempenho individual")
    print("5  - Consultar resumo da turma")
    print("6  - Alterar cadastro")
    print("7  - Excluir estudante")
    print("8  - Visualizar matriz de notas")
    print("9  - Consultar análise estatística")
    print("10 - Consultar ranking acadêmico")
    print("11 - Realizar busca recursiva")
    print("12 - Consultar média por recursividade")
    print("13 - Gerar relatório consolidado")
    print("0  - Encerrar aplicação")
    print("=" * 42)


def main():
    """Ponto de entrada: laço principal do programa."""
    estudantes = []

    while True:
        limpar_tela()
        exibir_menu()
        opcao = input("Informe a opção desejada: ").strip()

        match opcao:
            case "1":
                cadastrar_estudante(estudantes)
                pausar()
            case "2":
                listar_estudantes(estudantes)
                pausar()
            case "3":
                registrar_notas(estudantes)
                pausar()
            case "4":
                consultar_desempenho(estudantes)
                pausar()
            case "5":
                resumo_turma(estudantes)
                pausar()
            case "6":
                alterar_cadastro(estudantes)
                pausar()
            case "7":
                excluir_estudante(estudantes)
                pausar()
            case "8":
                visualizar_matriz(estudantes)
                pausar()
            case "9":
                consultar_analise_estatistica(estudantes)
                pausar()
            case "10":
                consultar_ranking(estudantes)
                pausar()
            case "11":
                realizar_busca_recursiva(estudantes)
                pausar()
            case "12":
                consultar_media_recursiva(estudantes)
                pausar()
            case "13":
                relatorio_consolidado(estudantes)
                pausar()
            case "0":
                limpar_tela()
                print("Encerrando o SIGA-Python. Até logo!")
                break
            case _:
                print(">> Opção inválida. Tente novamente.")
                pausar()


if __name__ == "__main__":
    main()
