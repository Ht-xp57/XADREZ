# Controle de Partidas de Xadrez
# Projeto em Python com SQLite para registrar partidas e gerar relatórios.
# O banco de dados fica no arquivo xadrez.db, criado automaticamente.

import sqlite3

ARQUIVO_BANCO = "xadrez.db"


def conectar():
    """Abre a conexão com o banco de dados SQLite."""
    return sqlite3.connect(ARQUIVO_BANCO)


def criar_tabela():
    """Cria a tabela de partidas, se ela ainda não existir."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS partidas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            oponente TEXT NOT NULL,
            resultado TEXT NOT NULL,
            abertura TEXT
        )
        """
    )
    conexao.commit()
    conexao.close()


def adicionar_partida():
    """Pede os dados da partida e salva no banco com INSERT."""
    data = input("Data da partida (ex.: 13/12/2026): ").strip()
    oponente = input("Nome do oponente: ").strip()
    abertura = input("Abertura jogada (ex.: Italiana): ").strip()

    print("Resultado: 1 = vitória, 2 = empate, 3 = derrota")
    escolha = input("Escolha o resultado: ").strip()
    resultados = {"1": "vitoria", "2": "empate", "3": "derrota"}

    if escolha not in resultados:
        print("Resultado inválido, partida não salva.")
        return
    if not data or not oponente:
        print("Data e oponente são obrigatórios.")
        return

    conexao = conectar()
    cursor = conexao.cursor()
    # Os sinais de ? são substituídos pelos valores da tupla.
    # Isso evita erros e protege contra SQL injection.
    cursor.execute(
        "INSERT INTO partidas (data, oponente, resultado, abertura) VALUES (?, ?, ?, ?)",
        (data, oponente, resultados[escolha], abertura),
    )
    conexao.commit()
    conexao.close()
    print("Partida registrada com sucesso!")


def listar_partidas():
    """Lista todas as partidas salvas, da mais recente para a mais antiga."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "SELECT id, data, oponente, resultado, abertura FROM partidas ORDER BY id DESC"
    )
    partidas = cursor.fetchall()
    conexao.close()

    if not partidas:
        print("Nenhuma partida registrada ainda.")
        return

    print("\n--- Minhas partidas ---")
    for id_partida, data, oponente, resultado, abertura in partidas:
        print(
            f"{id_partida}. {data} | vs {oponente} | {resultado} | "
            f"abertura: {abertura or 'não informada'}"
        )


def editar_resultado():
    """Altera o resultado de uma partida pelo id, usando UPDATE."""
    listar_partidas()
    id_texto = input("Id da partida para editar: ").strip()
    if not id_texto.isdigit():
        print("Digite apenas o número do id.")
        return

    print("Novo resultado: 1 = vitória, 2 = empate, 3 = derrota")
    escolha = input("Escolha o resultado: ").strip()
    resultados = {"1": "vitoria", "2": "empate", "3": "derrota"}
    if escolha not in resultados:
        print("Resultado inválido, nada foi alterado.")
        return

    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "UPDATE partidas SET resultado = ? WHERE id = ?",
        (resultados[escolha], int(id_texto)),
    )
    conexao.commit()
    alteradas = cursor.rowcount
    conexao.close()

    if alteradas:
        print("Resultado atualizado!")
    else:
        print("Nenhuma partida encontrada com esse id.")


def excluir_partida():
    """Exclui uma partida pelo id, usando DELETE."""
    listar_partidas()
    id_texto = input("Id da partida para excluir: ").strip()
    if not id_texto.isdigit():
        print("Digite apenas o número do id.")
        return

    confirmacao = input("Tem certeza? Digite s para confirmar: ").strip().lower()
    if confirmacao != "s":
        print("Exclusão cancelada.")
        return

    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM partidas WHERE id = ?", (int(id_texto),))
    conexao.commit()
    excluidas = cursor.rowcount
    conexao.close()

    if excluidas:
        print("Partida excluída.")
    else:
        print("Nenhuma partida encontrada com esse id.")


def mostrar_relatorio():
    """Mostra totais, aproveitamento e aberturas mais jogadas."""
    conexao = conectar()
    cursor = conexao.cursor()

    # Conta quantas partidas existem de cada resultado
    cursor.execute(
        "SELECT resultado, COUNT(*) FROM partidas GROUP BY resultado"
    )
    contagens = dict(cursor.fetchall())

    # Lista as aberturas mais jogadas, da maior para a menor
    cursor.execute(
        """
        SELECT abertura, COUNT(*) AS total
        FROM partidas
        WHERE abertura IS NOT NULL AND abertura != ''
        GROUP BY abertura
        ORDER BY total DESC
        """
    )
    aberturas = cursor.fetchall()
    conexao.close()

    vitorias = contagens.get("vitoria", 0)
    empates = contagens.get("empate", 0)
    derrotas = contagens.get("derrota", 0)
    total = vitorias + empates + derrotas

    if total == 0:
        print("Nenhuma partida registrada ainda.")
        return

    # Aproveitamento: vitória vale 1 ponto, empate vale meio ponto
    aproveitamento = (vitorias + empates * 0.5) / total * 100

    print("\n--- Relatório ---")
    print(f"Total de partidas: {total}")
    print(f"Vitórias: {vitorias} | Empates: {empates} | Derrotas: {derrotas}")
    print(f"Aproveitamento: {aproveitamento:.1f}%")

    if aberturas:
        print("\nAberturas mais jogadas:")
        for abertura, quantidade in aberturas:
            print(f"- {abertura}: {quantidade} partida(s)")


def mostrar_menu():
    print("\n=== Controle de Xadrez ===")
    print("1. Adicionar partida")
    print("2. Listar partidas")
    print("3. Editar resultado")
    print("4. Excluir partida")
    print("5. Ver relatório")
    print("0. Sair")


def main():
    criar_tabela()

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            adicionar_partida()
        elif opcao == "2":
            listar_partidas()
        elif opcao == "3":
            editar_resultado()
        elif opcao == "4":
            excluir_partida()
        elif opcao == "5":
            mostrar_relatorio()
        elif opcao == "0":
            print("Até logo! Bons jogos.")
            break
        else:
            print("Opção inválida, tente de novo.")


if __name__ == "__main__":
    main()
