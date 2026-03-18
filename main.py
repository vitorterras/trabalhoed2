import time
import re
from avl import AVL


def carregaTexto(nomeArquivo, arvore):
    with open(nomeArquivo, "r", encoding="utf-8") as f:
        linhas = f.readlines()

    for numLinha, linha in enumerate(linhas, start=1):
        palavras = re.split(r"[^a-zA-ZÀ-ÿ]+", linha)
        for palavra in palavras:
            palavra = palavra.lower().strip()
            if palavra:
                arvore.insere(palavra, numLinha)


def main():
    arvore = AVL()

    inicio = time.time()
    carregaTexto("texto_origem.txt", arvore)
    fim = time.time()

    print("------------------")
    print("Indice:")
    arvore.emOrdem()

    print()
    print(f"Numero total de palavras: {arvore.total_palavras}")
    print(f"Numero de palavras distintas: {arvore.total_distintas}")
    print(f"Total de palavras descartadas (repetidas): {arvore.total_descartadas}")
    tempo = round(fim - inicio, 3)
    print(f"Tempo de construcao do indice usando arvore AVL: {tempo}s.")
    print(f"Total de rotacoes executadas: {arvore.total_rotacoes}")

    arvore.salvaIndice("indice_saida.txt")

    print("\n--- Busca por palavra ---")
    palavraBusca = "gama"
    no = arvore.buscaNo(palavraBusca)
    if no:
        linhasStr = ",".join(str(l) for l in no.linhas)
        print(f"'{palavraBusca}' encontrada nas linhas: {linhasStr}")
    else:
        print(f"'{palavraBusca}' nao encontrada.")

    print("\n--- Busca por prefixo ---")
    prefixo = "lus"
    resultado = arvore.buscaPrefixo(prefixo)
    print(f"Palavras com prefixo '{prefixo}': {sorted(resultado)}")

    print("\n--- Medidor de equilibrio ---")
    palavraMe = "gama"
    resultadoMe = arvore.medidorEquilibrio(palavraMe)
    if resultadoMe == 0:
        print(f"A palavra '{palavraMe}' esta em equilibrio (ME = 0).")
    elif resultadoMe == 1:
        print(f"A palavra '{palavraMe}' existe mas nao esta em equilibrio.")
    else:
        print(f"A palavra '{palavraMe}' nao foi encontrada na arvore.")

    print("\n--- Palavra mais frequente ---")
    noFreq = arvore.maisFrecuente()
    if noFreq:
        print(f"Palavra mais frequente: '{noFreq.info}' aparece em {len(noFreq.linhas)} linhas.")

    print("\n--- Remocao de palavra ---")
    palavraRemover = "gama"
    linhaRemover = 2
    print(f"Removendo '{palavraRemover}' da linha {linhaRemover}...")
    arvore.remove(palavraRemover, linhaRemover)
    noApos = arvore.buscaNo(palavraRemover)
    if noApos:
        linhasStr = ",".join(str(l) for l in noApos.linhas)
        print(f"'{palavraRemover}' ainda existe nas linhas: {linhasStr}")
    else:
        print(f"'{palavraRemover}' foi completamente removida da arvore.")


main()
