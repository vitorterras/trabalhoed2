from no import NO


class AVL:
    def __init__(self):
        self.__raiz = None
        self.total_palavras = 0
        self.total_distintas = 0
        self.total_descartadas = 0
        self.total_rotacoes = 0

    def __altura(self, no):
        if(no == None):
            return -1
        else:
            return no.altura

    def __fatorBalanceamento(self, no):
        return self.__altura(no.esq) - self.__altura(no.dir)

    def __maior(self, x, y):
        if(x > y):
            return x
        else:
            return y

    def __RotacaoLL(self, A):
        B = A.esq
        A.esq = B.dir
        B.dir = A
        A.altura = self.__maior(self.__altura(A.esq), self.__altura(A.dir)) + 1
        B.altura = self.__maior(self.__altura(B.esq), A.altura) + 1
        self.total_rotacoes += 1
        return B

    def __RotacaoRR(self, A):
        B = A.dir
        A.dir = B.esq
        B.esq = A
        A.altura = self.__maior(self.__altura(A.esq), self.__altura(A.dir)) + 1
        B.altura = self.__maior(self.__altura(B.dir), A.altura) + 1
        self.total_rotacoes += 1
        return B

    def __RotacaoLR(self, A):
        A.esq = self.__RotacaoRR(A.esq)
        A = self.__RotacaoLL(A)
        return A

    def __RotacaoRL(self, A):
        A.dir = self.__RotacaoLL(A.dir)
        A = self.__RotacaoRR(A)
        return A

    def busca(self, valor):
        if(self.__raiz == None):
            return False
        atual = self.__raiz
        while(atual != None):
            if(valor == atual.info):
                return True
            if(valor > atual.info):
                atual = atual.dir
            else:
                atual = atual.esq
        return False

    def buscaNo(self, valor):
        atual = self.__raiz
        while(atual != None):
            if(valor == atual.info):
                return atual
            if(valor > atual.info):
                atual = atual.dir
            else:
                atual = atual.esq
        return None

    def __insereValor(self, atual, valor, linha):
        if(atual == None):
            novo = NO(valor)
            novo.linhas.append(linha)
            return novo, True
        else:
            if(valor < atual.info):
                atual.esq, nova = self.__insereValor(atual.esq, valor, linha)
                fb = self.__fatorBalanceamento(atual)
                if(fb >= 2):
                    if(self.__fatorBalanceamento(atual.esq) >= 0):
                        atual = self.__RotacaoLL(atual)
                    else:
                        atual = self.__RotacaoLR(atual)
            elif(valor > atual.info):
                atual.dir, nova = self.__insereValor(atual.dir, valor, linha)
                fb = self.__fatorBalanceamento(atual)
                if(fb <= -2):
                    if(self.__fatorBalanceamento(atual.dir) <= 0):
                        atual = self.__RotacaoRR(atual)
                    else:
                        atual = self.__RotacaoRL(atual)
            else:
                if linha not in atual.linhas:
                    atual.linhas.append(linha)
                nova = False
                return atual, nova

            atual.altura = self.__maior(self.__altura(atual.esq), self.__altura(atual.dir)) + 1
            return atual, nova

    def insere(self, valor, linha):
        self.total_palavras += 1
        self.__raiz, nova = self.__insereValor(self.__raiz, valor, linha)
        if nova:
            self.total_distintas += 1
        else:
            self.total_descartadas += 1

    def __procuraMenor(self, atual):
        no1 = atual
        no2 = atual.esq
        while(no2 != None):
            no1 = no2
            no2 = no2.esq
        return no1

    def __removeValor(self, atual, valor, linha):
        if(atual == None):
            return None

        if(atual.info == valor):
            if linha is not None:
                if linha in atual.linhas:
                    atual.linhas.remove(linha)
                if len(atual.linhas) == 0:
                    return self.__removeNo(atual)
                return atual
            else:
                return self.__removeNo(atual)
        elif(valor < atual.info):
            atual.esq = self.__removeValor(atual.esq, valor, linha)
            fb = self.__fatorBalanceamento(atual)
            if(fb <= -2):
                if(self.__fatorBalanceamento(atual.dir) <= 0):
                    atual = self.__RotacaoRR(atual)
                else:
                    atual = self.__RotacaoRL(atual)
        else:
            atual.dir = self.__removeValor(atual.dir, valor, linha)
            fb = self.__fatorBalanceamento(atual)
            if(fb >= 2):
                if(self.__fatorBalanceamento(atual.esq) >= 0):
                    atual = self.__RotacaoLL(atual)
                else:
                    atual = self.__RotacaoLR(atual)

        if(atual != None):
            atual.altura = self.__maior(self.__altura(atual.esq), self.__altura(atual.dir)) + 1

        return atual

    def __removeNo(self, atual):
        if(atual.esq == None or atual.dir == None):
            if(atual.esq != None):
                atual = atual.esq
            else:
                atual = atual.dir
        else:
            temp = self.__procuraMenor(atual.dir)
            atual.info = temp.info
            atual.linhas = temp.linhas
            atual.dir = self.__removeValor(atual.dir, temp.info, None)
            if(atual != None):
                atual.altura = self.__maior(self.__altura(atual.esq), self.__altura(atual.dir)) + 1
        return atual

    def remove(self, valor, linha=None):
        if(self.__raiz == None or not self.busca(valor)):
            return False
        else:
            self.__raiz = self.__removeValor(self.__raiz, valor, linha)
            return True

    def buscaPrefixo(self, prefixo):
        resultado = []
        self.__buscaPrefixoAux(self.__raiz, prefixo, resultado)
        return resultado

    def __buscaPrefixoAux(self, atual, prefixo, resultado):
        if atual == None:
            return
        if atual.info.startswith(prefixo):
            resultado.append(atual.info)
        if prefixo <= atual.info:
            self.__buscaPrefixoAux(atual.esq, prefixo, resultado)
        self.__buscaPrefixoAux(atual.dir, prefixo, resultado)

    def medidorEquilibrio(self, valor):
        no = self.buscaNo(valor)
        if no == None:
            return -1
        esq = self.__contaNos(no.esq)
        dir = self.__contaNos(no.dir)
        me = esq - dir
        if me == 0:
            return 0
        else:
            print(f"Medidor de equilibrio de '{valor}': {me}")
            return 1

    def __contaNos(self, no):
        if no == None:
            return 0
        return 1 + self.__contaNos(no.esq) + self.__contaNos(no.dir)

    def maisFrecuente(self):
        return self.__maisFrecuenteAux(self.__raiz, None)

    def __maisFrecuenteAux(self, atual, melhor):
        if atual == None:
            return melhor
        if melhor == None or len(atual.linhas) > len(melhor.linhas):
            melhor = atual
        melhor = self.__maisFrecuenteAux(atual.esq, melhor)
        melhor = self.__maisFrecuenteAux(atual.dir, melhor)
        return melhor

    def __emOrdem(self, raiz):
        if(raiz != None):
            self.__emOrdem(raiz.esq)
            linhas_str = ",".join(str(l) for l in raiz.linhas)
            print(f"{raiz.info} {linhas_str}")
            self.__emOrdem(raiz.dir)

    def emOrdem(self):
        if(self.__raiz != None):
            self.__emOrdem(self.__raiz)

    def salvaIndice(self, nome_arquivo):
        with open(nome_arquivo, "w", encoding="utf-8") as f:
            self.__salvaEmOrdem(self.__raiz, f)
            f.write(f"Numero total de palavras: {self.total_palavras}\n")
            f.write(f"Numero de palavras distintas: {self.total_distintas}\n")
            f.write(f"Total de palavras descartadas (repetidas): {self.total_descartadas}\n")
            f.write(f"Total de rotacoes executadas: {self.total_rotacoes}\n")

    def __salvaEmOrdem(self, atual, f):
        if atual == None:
            return
        self.__salvaEmOrdem(atual.esq, f)
        linhas_str = ",".join(str(l) for l in atual.linhas)
        f.write(f"{atual.info} {linhas_str}\n")
        self.__salvaEmOrdem(atual.dir, f)
