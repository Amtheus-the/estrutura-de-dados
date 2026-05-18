# =============================================================================
#  GymFlow - Sistema de Gestão de Academia
#  Disciplina: Estrutura de Dados I
#  Implementa manualmente: Lista Encadeada, Fila (FIFO), Pilha (LIFO), Quick Sort
# =============================================================================

import time
import os
import sys

# Garante que o terminal aceite caracteres acentuados no Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stdin, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8")

# ===========================================================================
#  NÓ GENÉRICO
#  Bloco fundamental de todas as estruturas. Cada nó guarda um dado e um
#  ponteiro (referência) para o próximo nó na memória.
# ===========================================================================
class No:
    """Nó genérico com ponteiro para o próximo elemento."""
    def __init__(self, dado):
        self.dado = dado        # conteúdo armazenado (aluno, aula, string…)
        self.proximo = None     # ponteiro -> próximo nó (None = fim da cadeia)


# ===========================================================================
#  LISTA ENCADEADA
#  Cada elemento aponta para o seguinte. Sem array interno — só ponteiros.
#  Usada para: lista de alunos e lista de aulas.
# ===========================================================================
class ListaEncadeada:
    def __init__(self):
        self.cabeca = None   # primeiro nó da lista (None = lista vazia)
        self.tamanho = 0

    # -----------------------------------------------------------------------
    #  inserir_fim — O(n): percorre até o último nó e liga o novo
    # -----------------------------------------------------------------------
    def inserir_fim(self, dado):
        novo_no = No(dado)
        if self.cabeca is None:          # lista vazia: novo nó é a cabeça
            self.cabeca = novo_no
        else:
            atual = self.cabeca
            while atual.proximo is not None:   # caminha até o último nó
                atual = atual.proximo
            atual.proximo = novo_no            # liga o último ao novo
        self.tamanho += 1

    # -----------------------------------------------------------------------
    #  remover_por_cpf — O(n): busca o nó e ajusta ponteiros para excluí-lo
    # -----------------------------------------------------------------------
    def remover_por_cpf(self, cpf):
        atual = self.cabeca
        anterior = None
        while atual is not None:
            if atual.dado.cpf == cpf:
                if anterior is None:              # removendo a cabeça
                    self.cabeca = atual.proximo
                else:
                    anterior.proximo = atual.proximo  # "pula" o nó removido
                self.tamanho -= 1
                return atual.dado                 # retorna o aluno removido
            anterior = atual
            atual = atual.proximo
        return None   # não encontrado

    # -----------------------------------------------------------------------
    #  buscar_por_cpf — O(n): percorre comparando cada CPF
    # -----------------------------------------------------------------------
    def buscar_por_cpf(self, cpf):
        atual = self.cabeca
        while atual is not None:
            if atual.dado.cpf == cpf:
                return atual.dado
            atual = atual.proximo
        return None

    # -----------------------------------------------------------------------
    #  buscar_por_id — O(n)
    # -----------------------------------------------------------------------
    def buscar_por_id(self, id_):
        atual = self.cabeca
        while atual is not None:
            if atual.dado.id == id_:
                return atual.dado
            atual = atual.proximo
        return None

    # -----------------------------------------------------------------------
    #  para_lista_python — auxiliar para o Quick Sort (converte em array temp)
    # -----------------------------------------------------------------------
    def para_lista_python(self):
        elementos = []
        atual = self.cabeca
        while atual is not None:
            elementos.append(atual.dado)
            atual = atual.proximo
        return elementos

    # -----------------------------------------------------------------------
    #  reconstruir_de_lista — reconstrói a lista encadeada após ordenação
    # -----------------------------------------------------------------------
    def reconstruir_de_lista(self, lista):
        self.cabeca = None
        self.tamanho = 0
        for item in lista:
            self.inserir_fim(item)

    # -----------------------------------------------------------------------
    #  percorrer — retorna todos os dados como lista Python (somente leitura)
    # -----------------------------------------------------------------------
    def percorrer(self):
        resultado = []
        atual = self.cabeca
        while atual is not None:
            resultado.append(atual.dado)
            atual = atual.proximo
        return resultado

    def esta_vazia(self):
        return self.cabeca is None


# ===========================================================================
#  FILA (FIFO) COM NÓS MANUAIS
#  Primeiro a entrar é o primeiro a sair.
#  Ponteiros: inicio (dequeue) e fim (enqueue) — ambas as operações O(1).
#  Usada para: catraca de entrada e fila de espera de aulas lotadas.
# ===========================================================================
class Fila:
    def __init__(self, nome="Fila"):
        self.inicio = None   # ponteiro para o primeiro nó (saída)
        self.fim = None      # ponteiro para o último nó  (entrada)
        self.tamanho = 0
        self.nome = nome

    # -----------------------------------------------------------------------
    #  enqueue — O(1): insere sempre no fim
    # -----------------------------------------------------------------------
    def enqueue(self, dado):
        novo_no = No(dado)
        if self.fim is None:             # fila vazia
            self.inicio = novo_no
            self.fim = novo_no
        else:
            self.fim.proximo = novo_no   # liga o antigo fim ao novo nó
            self.fim = novo_no           # atualiza ponteiro fim
        self.tamanho += 1

    # -----------------------------------------------------------------------
    #  dequeue — O(1): remove sempre do início
    # -----------------------------------------------------------------------
    def dequeue(self):
        if self.inicio is None:
            return None
        dado = self.inicio.dado
        self.inicio = self.inicio.proximo   # avança o ponteiro de início
        if self.inicio is None:             # fila ficou vazia
            self.fim = None
        self.tamanho -= 1
        return dado

    # -----------------------------------------------------------------------
    #  peek — O(1): consulta o próximo sem remover
    # -----------------------------------------------------------------------
    def peek(self):
        if self.inicio is None:
            return None
        return self.inicio.dado

    def esta_vazia(self):
        return self.inicio is None

    # -----------------------------------------------------------------------
    #  percorrer — lista todos os elementos da fila (para exibição)
    # -----------------------------------------------------------------------
    def percorrer(self):
        resultado = []
        atual = self.inicio
        while atual is not None:
            resultado.append(atual.dado)
            atual = atual.proximo
        return resultado


# ===========================================================================
#  PILHA (LIFO) COM NÓS MANUAIS
#  Último a entrar é o primeiro a sair.
#  Ponteiro: topo — push e pop em O(1).
#  Usada para: histórico de ações do recepcionista (auditoria + desfazer).
# ===========================================================================
class Pilha:
    def __init__(self):
        self.topo = None    # ponteiro para o nó do topo
        self.tamanho = 0

    # -----------------------------------------------------------------------
    #  push — O(1): empilha no topo
    # -----------------------------------------------------------------------
    def push(self, dado):
        novo_no = No(dado)
        novo_no.proximo = self.topo   # novo nó aponta para o antigo topo
        self.topo = novo_no           # topo passa a ser o novo nó
        self.tamanho += 1

    # -----------------------------------------------------------------------
    #  pop — O(1): desempilha do topo
    # -----------------------------------------------------------------------
    def pop(self):
        if self.topo is None:
            return None
        dado = self.topo.dado
        self.topo = self.topo.proximo   # topo recua para o nó anterior
        self.tamanho -= 1
        return dado

    # -----------------------------------------------------------------------
    #  peek — O(1): consulta o topo sem remover
    # -----------------------------------------------------------------------
    def peek(self):
        if self.topo is None:
            return None
        return self.topo.dado

    def esta_vazia(self):
        return self.topo is None

    # -----------------------------------------------------------------------
    #  percorrer — do topo à base (para exibição do histórico)
    # -----------------------------------------------------------------------
    def percorrer(self):
        resultado = []
        atual = self.topo
        while atual is not None:
            resultado.append(atual.dado)
            atual = atual.proximo
        return resultado


# ===========================================================================
#  QUICK SORT MANUAL
#  Algoritmo de divisão e conquista. Escolhe um pivô, particiona a lista em
#  "menores" e "maiores", e ordena recursivamente cada parte.
#  Complexidade média O(n log n).
#  ATENÇÃO: não usa sorted() nem .sort() — implementação 100% manual.
# ===========================================================================
def quick_sort(lista, chave):
    """
    Ordena uma lista Python temporária usando Quick Sort manual.
    'lista'  -> lista Python com os dados extraídos da lista encadeada
    'chave'  -> função lambda que extrai o valor de comparação (ex: nome)
    """
    if len(lista) <= 1:
        return lista                    # caso base: 0 ou 1 elemento já está ordenado

    # escolha do pivô: elemento do meio (estratégia mediana simples)
    meio = len(lista) // 2
    pivo = lista[meio]
    valor_pivo = chave(pivo)

    # particionamento manual em três grupos
    menores = []
    iguais = []
    maiores = []

    for item in lista:
        v = chave(item)
        if v < valor_pivo:
            menores.append(item)
        elif v == valor_pivo:
            iguais.append(item)
        else:
            maiores.append(item)

    # recursão: ordena menores e maiores, depois concatena
    return quick_sort(menores, chave) + iguais + quick_sort(maiores, chave)


# ===========================================================================
#  MODELOS DE DADOS
# ===========================================================================
class Aluno:
    _contador = 1  # gerador simples de IDs únicos

    def __init__(self, nome, cpf, plano):
        self.id = Aluno._contador
        Aluno._contador += 1
        self.nome = nome
        self.cpf = cpf       # identificador único do aluno
        self.plano = plano   # "Básico", "Premium", "Anual"

    def __str__(self):
        return f"[{self.id:03d}] {self.nome} | CPF: {self.cpf} | Plano: {self.plano}"


class Aula:
    _contador = 1

    def __init__(self, nome, horario, capacidade_maxima):
        self.id = Aula._contador
        Aula._contador += 1
        self.nome = nome
        self.horario = horario
        self.capacidade_maxima = capacidade_maxima
        self.inscritos = 0                    # contador de vagas ocupadas
        self.lista_inscritos = ListaEncadeada()   # alunos inscritos
        self.fila_espera = Fila(f"Espera-{nome}") # fila quando lotada

    def esta_lotada(self):
        return self.inscritos >= self.capacidade_maxima

    def __str__(self):
        status = "LOTADA" if self.esta_lotada() else f"{self.capacidade_maxima - self.inscritos} vagas"
        return (f"[{self.id}] {self.nome} | {self.horario} | "
                f"Inscritos: {self.inscritos}/{self.capacidade_maxima} | {status}")


class AcaoAuditoria:
    """Registro de uma ação para a pilha de histórico."""
    def __init__(self, tipo, descricao, dados=None):
        self.tipo = tipo           # "CADASTRO", "INSCRICAO", "CANCELAMENTO" etc.
        self.descricao = descricao # texto legível
        self.dados = dados         # objeto original (para desfazer)
        self.timestamp = time.strftime("%H:%M:%S")

    def __str__(self):
        return f"[{self.timestamp}] {self.tipo}: {self.descricao}"


# ===========================================================================
#  SISTEMA CENTRAL — GymFlow
# ===========================================================================
class GymFlow:
    def __init__(self):
        # --- estruturas principais ---
        self.lista_alunos = ListaEncadeada()   # todos os alunos cadastrados
        self.lista_aulas = ListaEncadeada()    # todas as aulas disponíveis
        self.catraca = Fila("Catraca")         # fila de entrada na academia
        self.pilha_historico = Pilha()         # auditoria de ações

        self._carregar_dados_demo()

    # -----------------------------------------------------------------------
    #  DADOS PRÉ-CARREGADOS PARA DEMONSTRAÇÃO
    # -----------------------------------------------------------------------
    def _carregar_dados_demo(self):
        # 5 alunos cadastrados
        alunos_demo = [
            ("Carlos Souza",    "111.111.111-11", "Premium"),
            ("Ana Lima",        "222.222.222-22", "Básico"),
            ("Bruno Martins",   "333.333.333-33", "Anual"),
            ("Diana Ferreira",  "444.444.444-44", "Premium"),
            ("Eduardo Costa",   "555.555.555-55", "Básico"),
        ]
        for nome, cpf, plano in alunos_demo:
            aluno = Aluno(nome, cpf, plano)
            self.lista_alunos.inserir_fim(aluno)

        # 3 aulas
        boxing   = Aula("Boxing",   "07:00", 20)
        spinning = Aula("Spinning", "08:00", 25)
        yoga     = Aula("Yoga",     "09:00", 15)

        # Deixa Boxing lotada artificialmente para demo de fila de espera
        boxing.inscritos = 20

        self.lista_aulas.inserir_fim(boxing)
        self.lista_aulas.inserir_fim(spinning)
        self.lista_aulas.inserir_fim(yoga)

        # Coloca 2 alunos já na fila de espera do Boxing
        a1 = self.lista_alunos.buscar_por_cpf("111.111.111-11")
        a2 = self.lista_alunos.buscar_por_cpf("222.222.222-22")
        if a1:
            boxing.fila_espera.enqueue(a1)
        if a2:
            boxing.fila_espera.enqueue(a2)

        # 2 ações já na pilha de auditoria
        self.pilha_historico.push(AcaoAuditoria(
            "CADASTRO", "Eduardo Costa cadastrado no plano Básico"))
        self.pilha_historico.push(AcaoAuditoria(
            "CADASTRO", "Diana Ferreira cadastrada no plano Premium"))

    # -----------------------------------------------------------------------
    #  OPERAÇÕES DE ALUNO
    # -----------------------------------------------------------------------
    def check_in_catraca(self, cpf):
        aluno = self.lista_alunos.buscar_por_cpf(cpf)
        if aluno is None:
            return False, "CPF não encontrado."
        self.catraca.enqueue(aluno)
        acao = AcaoAuditoria("CHECK-IN", f"{aluno.nome} entrou pela catraca", aluno)
        self.pilha_historico.push(acao)   # push automático na auditoria
        return True, f"Check-in realizado! Bem-vindo(a), {aluno.nome}!"

    def listar_aulas(self):
        return self.lista_aulas.percorrer()

    def inscrever_em_aula(self, cpf, id_aula):
        aluno = self.lista_alunos.buscar_por_cpf(cpf)
        if aluno is None:
            return False, "Aluno não encontrado."
        aula = self.lista_aulas.buscar_por_id(id_aula)
        if aula is None:
            return False, "Aula não encontrada."

        if aula.esta_lotada():
            # coloca na fila de espera FIFO
            aula.fila_espera.enqueue(aluno)
            acao = AcaoAuditoria(
                "FILA_ESPERA",
                f"{aluno.nome} entrou na fila de espera de {aula.nome}",
                {"aluno": aluno, "aula": aula}
            )
            self.pilha_historico.push(acao)   # push automático
            return True, (f"Aula lotada! {aluno.nome} foi adicionado(a) à "
                          f"fila de espera de {aula.nome} "
                          f"(posição {aula.fila_espera.tamanho}).")
        else:
            aula.lista_inscritos.inserir_fim(aluno)
            aula.inscritos += 1
            acao = AcaoAuditoria(
                "INSCRICAO",
                f"{aluno.nome} inscrito(a) em {aula.nome} ({aula.horario})",
                {"aluno": aluno, "aula": aula}
            )
            self.pilha_historico.push(acao)   # push automático
            return True, f"{aluno.nome} inscrito(a) em {aula.nome} com sucesso!"

    # -----------------------------------------------------------------------
    #  OPERAÇÕES DE RECEPCIONISTA
    # -----------------------------------------------------------------------
    def cadastrar_aluno(self, nome, cpf, plano):
        if self.lista_alunos.buscar_por_cpf(cpf):
            return False, "CPF já cadastrado."
        aluno = Aluno(nome, cpf, plano)
        self.lista_alunos.inserir_fim(aluno)
        acao = AcaoAuditoria(
            "CADASTRO",
            f"{nome} cadastrado(a) no plano {plano}",
            aluno
        )
        self.pilha_historico.push(acao)   # push automático
        return True, f"Aluno {nome} cadastrado com sucesso! ID: {aluno.id}"

    def cancelar_matricula(self, cpf):
        aluno = self.lista_alunos.remover_por_cpf(cpf)
        if aluno is None:
            return False, "CPF não encontrado."
        acao = AcaoAuditoria(
            "CANCELAMENTO",
            f"Matrícula de {aluno.nome} cancelada",
            aluno
        )
        self.pilha_historico.push(acao)   # push automático
        return True, f"Matrícula de {aluno.nome} cancelada."

    def desfazer_ultima_acao(self):
        acao = self.pilha_historico.pop()   # pop desempilha a última ação
        if acao is None:
            return False, "Nenhuma ação para desfazer."

        # reverte conforme o tipo de ação
        if acao.tipo == "CADASTRO" and acao.dados:
            self.lista_alunos.remover_por_cpf(acao.dados.cpf)
            return True, f"Desfeito: cadastro de {acao.dados.nome} removido."

        if acao.tipo == "CANCELAMENTO" and acao.dados:
            self.lista_alunos.inserir_fim(acao.dados)
            return True, f"Desfeito: {acao.dados.nome} reinserido na lista."

        if acao.tipo == "INSCRICAO" and acao.dados:
            aula = acao.dados["aula"]
            aluno = acao.dados["aluno"]
            aula.lista_inscritos.remover_por_cpf(aluno.cpf)
            aula.inscritos -= 1
            return True, f"Desfeito: inscrição de {aluno.nome} em {aula.nome} revertida."

        if acao.tipo == "FILA_ESPERA":
            return True, f"Desfeito: entrada na fila de espera removida do registro."

        if acao.tipo == "CHECK-IN":
            return True, f"Desfeito: check-in de {acao.dados.nome} removido do registro."

        return True, f"Ação '{acao.tipo}' desfeita (sem reversão de dados)."

    # -----------------------------------------------------------------------
    #  OPERAÇÕES DO GESTOR
    # -----------------------------------------------------------------------
    def gerar_dashboard(self):
        """Coleta e retorna todas as métricas do dashboard."""
        # --- Quick Sort nos alunos por nome ---
        inicio = time.time()
        elementos = self.lista_alunos.para_lista_python()
        ordenados = quick_sort(elementos, chave=lambda a: a.nome.lower())
        fim = time.time()
        tempo_ms = (fim - inicio) * 1000

        return {
            "total_alunos": self.lista_alunos.tamanho,
            "catraca_tamanho": self.catraca.tamanho,
            "historico_tamanho": self.pilha_historico.tamanho,
            "ultima_acao": self.pilha_historico.peek(),
            "tempo_quicksort_ms": round(tempo_ms, 4),
            "alunos_ordenados": ordenados,
            "aulas": self.lista_aulas.percorrer(),
        }


# ===========================================================================
#  INTERFACE CLI — MENUS
# ===========================================================================

def limpar():
    os.system("cls" if os.name == "nt" else "clear")


def linha(char="-", n=58):
    print(char * n)


def cabecalho(titulo):
    limpar()
    linha("=")
    print(f"  GymFlow  |  {titulo}")
    linha("=")


def pausar():
    input("\n  [ENTER] para continuar...")


# ---------------------------------------------------------------------------
#  MENU ALUNO
# ---------------------------------------------------------------------------
def menu_aluno(gym):
    while True:
        cabecalho("Área do Aluno")
        print("  [1] Check-in na catraca")
        print("  [2] Ver aulas disponíveis")
        print("  [3] Inscrever-se em aula")
        print("  [0] Voltar")
        linha()
        op = input("  Opção: ").strip()

        if op == "1":
            cabecalho("Check-in na Catraca")
            cpf = input("  CPF (ex: 111.111.111-11): ").strip()
            ok, msg = gym.check_in_catraca(cpf)
            print(f"\n  {'[OK]' if ok else '[ERRO]'} {msg}")
            pausar()

        elif op == "2":
            cabecalho("Aulas Disponiveis")
            aulas = gym.listar_aulas()
            if not aulas:
                print("  Nenhuma aula cadastrada.")
            for a in aulas:
                print(f"  {a}")
                if a.fila_espera.tamanho > 0:
                    print(f"     -> Fila de espera: {a.fila_espera.tamanho} pessoa(s)")
            pausar()

        elif op == "3":
            cabecalho("Inscricao em Aula")
            cpf = input("  Seu CPF: ").strip()
            aulas = gym.listar_aulas()
            for a in aulas:
                print(f"  {a}")
            try:
                id_aula = int(input("  ID da aula: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausar()
                continue
            ok, msg = gym.inscrever_em_aula(cpf, id_aula)
            print(f"\n  {'[OK]' if ok else '[ERRO]'} {msg}")
            pausar()

        elif op == "0":
            break


# ---------------------------------------------------------------------------
#  MENU RECEPCIONISTA
# ---------------------------------------------------------------------------
def menu_recepcionista(gym):
    while True:
        cabecalho("Área do Recepcionista")
        print("  [1] Cadastrar aluno")
        print("  [2] Cancelar matrícula")
        print("  [3] Desfazer última ação")
        print("  [4] Listar todos os alunos")
        print("  [0] Voltar")
        linha()
        op = input("  Opção: ").strip()

        if op == "1":
            cabecalho("Cadastrar Aluno")
            nome  = input("  Nome completo: ").strip()
            cpf   = input("  CPF: ").strip()
            print("  Planos: [1] Básico  [2] Premium  [3] Anual")
            plano_op = input("  Plano: ").strip()
            planos = {"1": "Básico", "2": "Premium", "3": "Anual"}
            plano = planos.get(plano_op, "Básico")
            ok, msg = gym.cadastrar_aluno(nome, cpf, plano)
            print(f"\n  {'[OK]' if ok else '[ERRO]'} {msg}")
            pausar()

        elif op == "2":
            cabecalho("Cancelar Matrícula")
            cpf = input("  CPF do aluno: ").strip()
            ok, msg = gym.cancelar_matricula(cpf)
            print(f"\n  {'[OK]' if ok else '[ERRO]'} {msg}")
            pausar()

        elif op == "3":
            cabecalho("Desfazer Última Ação")
            ok, msg = gym.desfazer_ultima_acao()
            print(f"\n  {'[OK]' if ok else '[ERRO]'} {msg}")
            pausar()

        elif op == "4":
            cabecalho("Lista de Alunos")
            alunos = gym.lista_alunos.percorrer()
            if not alunos:
                print("  Nenhum aluno cadastrado.")
            for a in alunos:
                print(f"  {a}")
            print(f"\n  Total: {gym.lista_alunos.tamanho} aluno(s)")
            pausar()

        elif op == "0":
            break


# ---------------------------------------------------------------------------
#  HELPER — imprime o dashboard (reutilizado no menu_gestor)
# ---------------------------------------------------------------------------
def _imprimir_dashboard(gym):
    d = gym.gerar_dashboard()

    linha("*")
    print("  DASHBOARD — GymFlow")
    linha("*")

    print(f"  Total de alunos cadastrados  : {d['total_alunos']}")
    print(f"  Alunos na fila da catraca    : {d['catraca_tamanho']}")
    print(f"  Acoes no historico (pilha)   : {d['historico_tamanho']}")

    ultima = d["ultima_acao"]
    print(f"  Ultima acao [peek da pilha]  : {ultima if ultima else 'Nenhuma'}")

    linha()
    print(f"  QUICK SORT — tempo de execucao: {d['tempo_quicksort_ms']} ms")
    print("  Alunos ordenados por nome:")
    for i, a in enumerate(d["alunos_ordenados"], 1):
        print(f"    {i:2}. {a.nome} | {a.plano}")

    linha()
    print("  AULAS E FILAS DE ESPERA:")
    for aula in d["aulas"]:
        vagas = aula.capacidade_maxima - aula.inscritos
        status = "LOTADA" if aula.esta_lotada() else f"{vagas} vagas livres"
        espera = aula.fila_espera.tamanho
        print(f"    {aula.nome} ({aula.horario}) | Inscritos: {aula.inscritos}/{aula.capacidade_maxima} | {status} | Fila espera: {espera}")
        if espera > 0:
            for pos, al in enumerate(aula.fila_espera.percorrer(), 1):
                print(f"         {pos}o na fila: {al.nome}")
    linha("*")
    return d


# ---------------------------------------------------------------------------
#  MENU GESTOR — DASHBOARD
# ---------------------------------------------------------------------------
def menu_gestor(gym):
    while True:
        # Dashboard aparece automaticamente ao entrar na area do gestor
        cabecalho("Area do Gestor")
        _imprimir_dashboard(gym)
        print()
        print("  [1] Atualizar dashboard")
        print("  [2] Ver fila da catraca (detalhes)")
        print("  [3] Ver filas de espera por aula (detalhes)")
        print("  [4] Ver historico de acoes (pilha)")
        print("  [0] Voltar")
        linha()
        op = input("  Opcao: ").strip()

        if op == "1":
            pass   # o loop já redesenha o dashboard no início

        elif op == "2":
            cabecalho("Fila da Catraca (FIFO)")
            fila = gym.catraca.percorrer()
            if not fila:
                print("  Catraca vazia no momento.")
            else:
                print(f"  Próximo a sair: {gym.catraca.peek().nome}")
                linha()
                for pos, al in enumerate(fila, 1):
                    print(f"  {pos}º {al}")
            pausar()

        elif op == "3":
            cabecalho("Filas de Espera por Aula")
            aulas = gym.lista_aulas.percorrer()
            for aula in aulas:
                print(f"\n  {aula.nome} ({aula.horario})")
                if aula.fila_espera.esta_vazia():
                    print("     Sem fila de espera.")
                else:
                    for pos, al in enumerate(aula.fila_espera.percorrer(), 1):
                        print(f"     {pos}º {al.nome}")
            pausar()

        elif op == "4":
            cabecalho("Histórico de Ações — Pilha (LIFO)")
            historico = gym.pilha_historico.percorrer()
            if not historico:
                print("  Pilha vazia.")
            else:
                print("  (Topo = mais recente)\n")
                for i, acao in enumerate(historico):
                    marcador = " < TOPO" if i == 0 else ""
                    print(f"  {acao}{marcador}")
            pausar()

        elif op == "0":
            break


# ---------------------------------------------------------------------------
#  MENU PRINCIPAL
# ---------------------------------------------------------------------------
def menu_principal():
    gym = GymFlow()

    while True:
        cabecalho("Menu Principal")
        print("  [1] Área do Aluno")
        print("  [2] Área do Recepcionista")
        print("  [3] Área do Gestor")
        print("  [4] Sair")
        linha()
        op = input("  Opção: ").strip()

        if op == "1":
            menu_aluno(gym)
        elif op == "2":
            menu_recepcionista(gym)
        elif op == "3":
            menu_gestor(gym)
        elif op == "4":
            limpar()
            print("\n  GymFlow encerrado. Até logo!\n")
            break
        else:
            print("  Opção inválida.")
            pausar()


# ===========================================================================
#  PONTO DE ENTRADA
# ===========================================================================
if __name__ == "__main__":
    menu_principal()
