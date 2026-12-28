#!/usr/bin/env python3
"""
A parte dos testes automáticos que é própria do SISTEMA DE JOGO (Eventos Finais):
a ficha inventada dos jogadores de teste, as regras dos dados e as rolagens que o Narrador falso faz.
O resto (testes/rodar_testes.py e testes/narrador_falso.py) é igual em todas as mesas.
"""

FICHA = """# Ficha — {nome}

- Jogador: {jogador}            - Crônica: Teste
- Ocupação: Jornalista          - Comunidade: Rua das Acácias
- Idade: 34                     - Sexo: feminino
- Residência: Porto Serrano     - Nascimento: Alvorada

## Características (metade e um quinto: arredonde para baixo)
| Característica | Valor | Metade | Quinto |
|---|---|---|---|
| FOR | 45 | 22 | 9 |
| CON | 60 | 30 | 12 |
| TAM | 55 | 27 | 11 |
| DES | 70 | 35 | 14 |
| APA | 60 | 30 | 12 |
| INT | 75 | 37 | 15 |
| POD | 55 | 27 | 11 |
| EDU | 80 | 40 | 16 |

## Atributos
- Pontos de Vida máx.: 11   atual: {pv}
- Lesão grave: {lesao}   - Morrendo: não   - Inconsciente: não
- Fé inicial: 55   máx.: 99   atual: {san}
- Abalo: nenhum
- Sorte: 50
- Movimento: 9   - Dano Extra: 0   - Corpo: 0

## Perícias (valor-base entre parênteses; "x" na coluna ✓ = marcada para a fase de desenvolvimento)
| Perícia | % | ✓ |
|---|---|---|
| Encontrar (25) | 60 | {marca} |
| Escutar (20) | 45 | |
| Esquivar (metade da DES) | 35 | |
| Língua Nativa (EDU) | 80 | |
| Lutar (Briga) (25) | 25 | |
| Escrituras (10) | 40 | |
| Psicologia (10) | 50 | |
| Pesquisa (20) | 55 | |
| Discernimento (05) | 30 | |
| Recursos (00) | 25 | — |

## Combate
| Arma | Perícia | Dano | Alcance | Ataques | Munição | Defeito |
|---|---|---|---|---|---|---|
| Desarmado | Lutar (Briga) | 1D3+DX | toque | 1 | — | — |
| Bastão de caminhada | Lutar (Briga) | 1D6+DX | toque | 1 | — | — |

## Antecedentes
- Descrição pessoal: magra, sempre com um bloco de notas
- Conexão-chave: o irmão desaparecido

## Finanças
- Nível de gastos: R$ 1.000   - Dinheiro: R$ 5.000   - Patrimônio: R$ 125.000
"""

# como o painel de combate mostra um personagem com a ficha "ferida" (ficha(..., ferida=True))
FERIDA_NO_COMBATE = "Lesão grave · PV 4/11"

# rolagem de jogador que o Narrador falso faz no modo grupo (comando depois de "python ")
ROLAGEM_DO_JOGADOR = 'ferramentas/rolar.py teste 60 --jogador "Bia" --motivo "Encontrar"'

# rolagens de exemplo: cada uma tem de virar um cartão de dados na interface (sistema.js: lerRolagens)
ROLAGENS_EXEMPLO = [
    ["teste", "55", "--jogador", "Bia", "--motivo", "Pesquisa"],
    ["teste", "55", "--dificuldade", "dificil", "--penalidade", "1"],
    ["teste", "40", "--bonus", "2", "--forcado", "--motivo", "Escalar"],
    ["fe", "45", "0/1D6", "--pod", "55", "--motivo", "um falso milagre"],
    ["fe", "50", "1/1D4+1"],
    ["dano", "1D8", "--dx", "1D4"],
    ["dano", "1D4", "--dx", "1D4", "--empala"],
    ["melhoria", "55", "--motivo", "Pesquisa"],
    ["caracteristicas"],
    ["rolar", "1D10"],
]
# o que a primeira rolagem de exemplo escreve (confere que o rolar.py funciona)
SAIDA_ROLAGEM = "TESTE 55%"


def ficha(nome, jogador="", ferida=False):
    """ferida=True: Lesão Grave com 4 de 11 PV, Fé abalada e uma perícia marcada."""
    return FICHA.format(nome=nome, jogador=jogador, pv=4 if ferida else 11, lesao="sim" if ferida else "não",
                        san=38 if ferida else 55, marca="x" if ferida else "")


def testes_dados(rolar, check, secao):
    """As regras dos dados, com dados combinados (sem sorte)."""
    secao("Dados (regras/livro.txt p. 7-9)")

    def com_dados(sequencias, f):
        """Roda f() com dados combinados: cada chamada de dado() devolve a próxima sequência da lista.
        No d100, a unidade vem primeiro e depois as dezenas (um 10 no dado vale 0)."""
        filas = [list(s) for s in sequencias]
        original = rolar.dado
        rolar.dado = lambda lados, n=1: filas.pop(0)
        try:
            return f()
        finally:
            rolar.dado = original

    def res(seq, *a, **k):
        return com_dados(seq, lambda: rolar.teste(*a, **k)[1])

    check(res([[5], [4]], 55) == "SUCESSO REGULAR", "45 contra 55: sucesso Regular", res([[5], [4]], 55))
    check(res([[7], [2]], 55) == "SUCESSO SÓLIDO", "27 contra 55: Sólido (metade, arredonda para baixo)")
    check(res([[1], [1]], 55) == "SUCESSO EXTREMO", "11 contra 55: Extremo (um quinto)")
    check(res([[1], [10]], 55) == "SUCESSO CRÍTICO", "01 é sempre crítico", res([[1], [10]], 55))
    check(res([[1], [10]], 0) == "SUCESSO CRÍTICO", "01 é crítico até com perícia 0")
    check(res([[10], [10]], 55) == "DESASTRE", "00 + 0 = 100: desastre")
    check(res([[10], [10]], 120) == "DESASTRE", "100 é desastre mesmo com valor acima de 100")
    check(res([[7], [9]], 55) == "FRACASSO", "97 contra 55 (precisa de 50+): fracasso, não desastre")
    check(res([[6], [9]], 45) == "DESASTRE", "96 contra 45 (precisa de menos de 50): desastre")
    check(res([[6], [9]], 55, "dificil") == "DESASTRE", "96 num Difícil de 55 (precisa de 27): desastre")
    r = res([[0], [4]], 55, "dificil")
    check(r.startswith("FRACASSO (alcançou Regular, precisava Difícil"), "40 num Difícil de 55: fracasso, mas mostra o nível", r)
    r = com_dados([[5], [4, 1]], lambda: rolar.teste(40, bonus=1))
    check("Resultado: 15" in r[0] and r[1] == "SUCESSO SÓLIDO", "dado de bônus: fica a menor dezena (45 ou 15 -> 15)", r[0])
    r = com_dados([[5], [4, 1]], lambda: rolar.teste(40, penalidade=1))
    check("Resultado: 45" in r[0] and r[1] == "FRACASSO", "dado de penalidade: fica a maior dezena (45 ou 15 -> 45)", r[0])
    r = com_dados([[10], [10, 5]], lambda: rolar.teste(40, bonus=1))
    check("Resultado: 50" in r[0], "bônus com unidade 0: 00+0 = 100 é a pior, fica 50", r[0])
    r = com_dados([[3], [2]], lambda: rolar.teste(50, bonus=1, penalidade=1))
    check("Dezenas: [20]" in r[0], "um bônus e uma penalidade se anulam: uma dezena só", r[0])
    r = com_dados([[3], [2, 6, 9]], lambda: rolar.teste(50, bonus=3))
    check("Dezenas: [20, 60, 90]" in r[0] and "no máximo 2" in r[0], "no máximo 2 dados de bônus", r[0])

    r = com_dados([[3], [8], [4]], lambda: rolar.fe(45, "0/1D6"))
    check("FRACASSO" in r[0] and "PERDE 4" in r[0] and "45 → 41" in r[0] and r[2].startswith("FÉ 45"), "Fé: falhou, perde a jogada da direita", r[0])
    r = com_dados([[3], [2]], lambda: rolar.fe(45, "1/1D6"))
    check("SUCESSO" in r[0] and "PERDE 1 " in r[0], "Fé: passou, perde o da esquerda", r[0])
    r = com_dados([[10], [10]], lambda: rolar.fe(45, "1/1D4+1"))
    check("DESASTRE" in r[0] and "PERDE 5 " in r[0], "Fé: desastre = perda máxima", r[0])
    r = com_dados([[3], [8], [6], [70]], lambda: rolar.fe(45, "0/1D6", pod=55))
    check("teste de POD 55: tirou 70, FALHOU" in r[0] and "abalo temporário" in r[0], "Fé: 5+ de uma vez rola POD; falhou = abalo", r[0])
    r = com_dados([[3], [8], [6], [20]], lambda: rolar.fe(45, "0/1D6", pod=55))
    check("PASSOU" in r[0], "Fé: 5+ de uma vez e passou no POD = firme", r[0])
    r = com_dados([[3], [8], [3]], lambda: rolar.fe(40, "0/1D6", hoje=6))
    check("crise de fé" in r[0], "Fé: 1/5 da Fé do dia = crise de fé", r[0])
    r = com_dados([[3], [8], [6]], lambda: rolar.fe(4, "0/1D6"))
    check("apostasia" in r[0] and "4 → 0" in r[0], "Fé: chegar a 0 = apostasia", r[0])
    try:
        com_dados([[3], [8]], lambda: rolar.fe(45, "1D6"))
        check(False, "perda de Fé sem barra é recusada")
    except SystemExit:
        check(True, "perda de Fé sem barra é recusada")

    r = com_dados([[5], [3]], lambda: rolar.dano("1D8", "1D4"))
    check("Dano: 8" in r[0], "dano: arma + dano extra", r[0])
    r = rolar.dano("1D3", "1D4", extremo=True)
    check("Dano: 7" in r[0], "sucesso Extremo sem empalar: dano máximo (1D3+1D4 = 7)", r[0])
    r = com_dados([[2]], lambda: rolar.dano("1D4", "1D4", empala=True))
    check("Dano: 10" in r[0], "empalamento: máximo + nova jogada da arma (4+4+2, p. 104)", r[0])
    r = com_dados([[1]], lambda: rolar.dano("1D6-2"))
    check("Dano: 0" in r[0], "dano nunca fica negativo", r[0])

    r = com_dados([[8], [6], [4]], lambda: rolar.melhoria(55))
    check("MELHOROU +4 (55 → 59)" in r[0], "melhoria: 68 > 55 ganha 1D10", r[0])
    r = com_dados([[8], [2]], lambda: rolar.melhoria(55))
    check("NÃO MELHOROU" in r[0], "melhoria: 28 <= 55 não melhora", r[0])
    r = com_dados([[7], [9], [3]], lambda: rolar.melhoria(98))
    check("MELHOROU" in r[0], "melhoria: acima de 95 sempre melhora", r[0])
    r = com_dados([[2], [9], [4]], lambda: rolar.melhoria(88))
    check("2D6 de Fé" in r[0], "melhoria: chegar a 90 dá 2D6 de Fé", r[0])

    r = com_dados([[6, 6, 6], [1, 1, 1], [3, 4, 5], [6, 5, 4], [2, 2, 2], [6, 6], [1, 1], [3, 3], [4, 4, 4]],
                  rolar.caracteristicas)
    check("FOR 90" in r[1] and "TAM 90" in r[1] and "INT 40" in r[1] and "Sorte 60" in r[1],
          "características: 3D6×5 e (2D6+6)×5", r[1])
    try:
        rolar.teste(50, "impossivel")
        check(False, "dificuldade desconhecida é recusada")
    except SystemExit:
        check(True, "dificuldade desconhecida é recusada")
    contagem = sum(1 for _ in range(4000) if rolar.percentil(0)[2] <= 10)
    check(250 < contagem < 560, f"d100 honesto: ~10% de 01-10 em 4000 rolagens ({contagem})")


# a árvore: fichas inventadas (as sorteadas no criar-ficha.html entram junto) e o que elas têm de mostrar
def _upar(ocupacao, san, pericias, maximo=99):
    c = {"FOR": 50, "CON": 60, "TAM": 55, "DES": 60, "APA": 45, "INT": 75, "POD": 55, "EDU": 70}
    linhas = "\n".join(f"| {n} | {v} | {v // 2} | {v // 5} |" for n, v in c.items())
    pers = "\n".join(f"| {n} | {v} | {m} |" for n, v, m in pericias)
    return (f"# Ficha — Teste Longo\n\n- Jogador: Bia              - Crônica: Névoa\n- Ocupação: {ocupacao}             - Era: Anos 1920\n\n"
            f"## Características (metade e um quinto)\n| Característica | Valor | Metade | Quinto |\n|---|---|---|---|\n{linhas}\n\n"
            f"## Atributos\n- Pontos de Vida máx.: 11   atual: 9\n- Lesão grave: não   - Morrendo: não   - Inconsciente: não\n- Fé inicial: 55   máx.: {maximo}   atual: {san}\n"
            f"- Sorte: 45\n- Movimento: 8   - Dano Extra: 0   - Corpo: 0\n\n## Perícias (valor-base entre parênteses)\n| Perícia | % | ✓ |\n|---|---|---|\n{pers}\n\n"
            "## Combate\n| Arma | Perícia | Dano | Alcance | Ataques | Munição | Defeito |\n|---|---|---|---|---|---|---|\n| Desarmado | Lutar (Briga) | 1D3+DX | toque | 1 | — | — |\n\n"
            "## Antecedentes\n- Traços: teimoso, Encontrar 25, atual: 3\n\n## Notas\n| Encontrar (25) | 60 | x |\nFé atual: 12 citada aqui não é a ficha.\n")


FICHAS_UPAR = [
    (_upar("Professora de Filosofia", 50, [("Encontrar (25)", 55, "x"), ("Escutar (20)", 20, "x"), ("Ciência (Química) (01)", 41, "✓"), ("Ciência (Biologia) (01)", 1, ""), ("História (05)", 88, "x"),
                                           ("Esquivar (metade da DES)", 30, "x"), ("Língua Nativa (EDU)", 97, "[x]"), ("Recursos (00)", 40, "x"), ("Lutar (Briga) (25)", 25, " ")]), []),
    (_upar("Médico", 88, [("Medicina (01)", 89, "x"), ("Primeiros Socorros (30)", 104, "x"), ("Psicologia (10)", 85, "x"), ("Observar pássaros", 12, "x"), ("Recursos (00)", 60, "—")], 90), []),
    (_upar("Domadora de leões", 0, [("Treinar Animais (05)", 60, "x"), ("Saltar (20)", 20, "")]), [])]
CRIADAS_UPAR = 12
SORTEIA = True                          # os dados rolam no servidor: a tela não sabe o valor antes

PEDIDO_UPAR = {"md": FICHAS_UPAR[0][0].replace("Teste Longo", "Teste Upar").replace("Jogador: Bia", "Jogador:"), "pedido": {"escolhas": [{"k": "p|Encontrar"}, {"k": "todas"}]},
               "espera": ["| Escutar (20) |", "| Ciência (Biologia) (01) | 1 |  |", "| Recursos (00) | 40 | x |", "| Encontrar (25) | 60 | x |", "Encontrar 25, atual: 3"]}


def dar_recurso(md, rnd):
    """Marca perícias ao acaso, como quem jogou mais um etapa."""
    import re
    a = md.index("## Perícias")
    b = md.index("\n## ", a)
    return md[:a] + re.sub(r"^(\| (?!Perícia|-)[^|]+\| *\d+ *\|)[^|\n]*\|", lambda m: m.group(1) + (" x |" if rnd.random() < .3 else "  |"), md[a:b], flags=re.M) + md[b:]


def conferir_upado(md, sistema):
    f, p = sistema.ler_ficha(md), []
    if any(not 0 <= x["valor"] <= 130 for x in f["pericias"]) or f["san"]["atual"] > max(f["san"]["max"], 0):
        p.append(f"valores fora do possível {f['san']}")
    if "Teste Longo" in md and ("| Encontrar (25) | 60 | x |\nFé atual: 12 citada" not in md or "atual: 9\n" not in md or "Encontrar 25, atual: 3" not in md):
        p.append("mexeu onde não devia")
    return p


def conferir_upar(sistema, dados, check):
    """A fase de desenvolvimento (p. 9), dado por dado."""
    import json
    import pathlib
    import re
    import subprocess
    import shutil

    class Dados:
        def __init__(self, *v):
            self.v = list(v)

        def randint(self, a, b):
            x = self.v.pop(0)
            assert a <= x <= b, (a, x, b)
            return x
    honestos = sistema._dados

    def rolar(ficha, ks, *d, feitos=()):
        sistema._dados = Dados(*d) if d else honestos
        try:
            novo, resumo, fez = sistema.evoluir(FICHAS_UPAR[ficha][0] if isinstance(ficha, int) else ficha, [{"k": k} for k in ks], {}, {"mestres": [], "feitos": {x: 1 for x in feitos}, "dados": dados})
            f = sistema.ler_ficha(novo)
            return {x["nome"]: x["valor"] for x in f["pericias"]}, f, novo, resumo, fez
        except ValueError as e:
            return str(e), None, "", [], []
        finally:
            sistema._dados = honestos
    v, f, novo, resumo, fez = rolar(0, ["p|Encontrar"], 56, 7)
    check(v["Encontrar"] == 62 and "| Encontrar (25) | 62 |   |" in novo.replace("|  |", "|   |").replace("| |", "|   |") and fez == ["p|Encontrar"], "tirou mais que o valor: +1D10 e a marca sai", resumo)
    v, f, novo, resumo, _ = rolar(0, ["p|Encontrar"], 55)
    check(v["Encontrar"] == 55 and not [x for x in f["pericias"] if x["nome"] == "Encontrar"][0]["marcada"], "igual ao valor: não sobe, e a marca sai do mesmo jeito", resumo)
    v, f, _, resumo, _ = rolar(0, ["p|Língua Nativa"], 96, 4)
    check(v["Língua Nativa"] == 101, "acima de 95 sempre sobe, mesmo com 97%", resumo)
    v, f, _, resumo, _ = rolar(0, ["p|História"], 89, 2, 6, 5)
    check(v["História"] == 90 and f["san"]["atual"] == 61, "chegou a 90%: +2D6 de Fé", resumo)
    v, f, _, resumo, _ = rolar(1, ["p|Medicina"], 90, 10, 6, 6)
    check(f["san"]["atual"] == 90, "a Fé não passa do máximo", resumo)
    v, f, _, resumo, _ = rolar(1, ["p|Primeiros Socorros"], 100, 3)
    check(v["Primeiros Socorros"] == 107 and f["san"]["atual"] == 88, "quem já tinha 90% não ganha Fé de novo", resumo)
    v, f, novo, resumo, fez = rolar(0, ["todas"])
    check(len(resumo) >= 6 and len(fez) == 6 and not any(x["marcada"] for x in f["pericias"] if x["nome"] != "Recursos") and v["Recursos"] == 40, "todas de uma vez, menos Recursos, que nunca rola", resumo)
    check(all(isinstance(rolar(*x)[0], str) for x in ((0, ["p|Recursos"]), (0, ["p|Lutar (Briga)"]), (0, ["p|Encontrar", "p|Encontrar"]), (0, ["todas", "todas"]), (0, ["todas", "p|Encontrar"]), (0, ["p|Voar"]), (0, ["p|encontrar"]), (2, ["p|Saltar"]), (0, []))),
          "sem marca, repetida, inventada ou nenhuma: recusada")
    check("nesta fase" in str(rolar(0, ["p|Encontrar"], feitos=["p|Encontrar"])[0]), "uma vez por fase, mesmo marcada de novo")
    sobe = [rolar(0, ["p|Encontrar"])[0]["Encontrar"] - 55 for _ in range(1500)]
    check(set(sobe) == set(range(11)) and .39 < sum(x > 0 for x in sobe) / 1500 < .51, "dados honestos: 55% sobe umas 45 vezes em 100", sum(x > 0 for x in sobe) / 1500)
    node = shutil.which("node")
    html = (pathlib.Path(__file__).resolve().parent.parent / "ferramentas" / "criar-ficha.html").read_text(encoding="utf-8")
    js = html[html.index("const CARACS="):html.index("const FORMULAS=")] + ";console.log(JSON.stringify({OCUP,PER0,PDICA}))"
    d = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, encoding="utf-8").stdout)
    ruins = [o["id"] for o in d["OCUP"] if o["id"] != "outra" and not any(o["id"] == x["id"] and o["sk"] == x["sk"] and o["nc"] == x["nc"] and o["f"] == x["f"] for x in dados["ocup"])]
    check(not ruins and d["PER0"] == dados["inicial"] and all(dados["pericias"][k] == t for k, t in d["PDICA"].items()), "a criação de ficha e a árvore têm as mesmas ocupações e perícias", ruins)
    check(re.search(r"evoluir\.py abrir", (pathlib.Path(__file__).resolve().parent.parent / "CLAUDE.md").read_text(encoding="utf-8")), "o Narrador sabe abrir a fase")


FICHAS_EVOLUCAO = [x[0] for x in FICHAS_UPAR]


def conferir_evolucao(d, check):
    por = {n["nome"]: n for g in d[0]["ramos"] for r in g["ramos"] for n in r["nos"]}
    check([x["eu"]["item"] for x in d[:3]] == ["professor", "medico", ""], "a ocupação sai da ficha, também no feminino", [x["eu"]["item"] for x in d])
    check(por["Encontrar"]["estado"] == "pode" and por["Lutar (Briga)"]["estado"] == "falta" and por["Recursos"]["estado"] == "outro" and por["Rolar todas"]["rotulo"] == "6 marcadas", "o que está marcado, no inicial e o que nunca rola")


# "- Situação: ..." que o Narrador escreve na ficha: as primeiras encerram o personagem, as outras não
SITUACOES_FIM = ["morto (sessão 3, na fuga pela serra)", "apostasia (sessão 5, aceitou a Marca)",
                 "apóstata, entregou os irmãos", "abandonou a fé (sessão 8)"]
SITUACOES_VIVO = ["crise de fé (sessão 4)", "preso por duas semanas", "ferido, escondido no sítio"]


def testes_ficha(sistema, check):
    """A mesa lê da ficha os valores certos (é o que aparece no painel e no combate)."""
    f = sistema.ler_ficha(ficha("Teste Bia", "Bia", ferida=True), "teste-bia.md")
    cab = dict(f["cabecalho"])
    check(f["nome"] == "Teste Bia" and cab.get("Jogador") == "Bia" and cab.get("Ocupação") == "Jornalista",
          "nome, jogador e ocupação vêm do cabeçalho", cab)
    c = {x["nome"]: x["valor"] for x in f["caracteristicas"]}
    check(c == {"FOR": 45, "CON": 60, "TAM": 55, "DES": 70, "APA": 60, "INT": 75, "POD": 55, "EDU": 80},
          "as 8 características com os valores", c)
    check(f["pv"] == {"max": 11, "atual": 4} and f["lesao"] and not f["morrendo"], "PV atual/máximo e Lesão grave",
          (f["pv"], f["lesao"]))
    check(f["san"]["inicial"] == 55 and f["san"]["atual"] == 38 and f["san"]["max"] == 99, "Fé", f["san"])
    check(f["insanidade"] == "nenhum", "Abalo", f["insanidade"])
    check(f["sorte"]["atual"] == 50 and f["pm"] is None, "Sorte, e nada de Pontos de Magia", (f["sorte"], f["pm"]))
    per = {x["nome"]: x for x in f["pericias"]}
    check(per.get("Encontrar", {}).get("valor") == 60 and per["Encontrar"]["base"] == 25 and per["Encontrar"]["marcada"],
          "perícia com valor, valor-base e marca para a fase de desenvolvimento", per.get("Encontrar"))
    check(per.get("Recursos", {}).get("sem_marca"), "Recursos nunca é marcado")
    check(any(a.get("Arma") == "Bastão de caminhada" and a.get("Dano") == "1D6+DX" for a in f["armas"]), "as armas da ficha",
          f["armas"])
    check(sistema.estado_ferimento(f) == FERIDA_NO_COMBATE, "a Lesão grave e os PV vão para o painel de combate",
          sistema.estado_ferimento(f))
    check(sistema.estado_ferimento(sistema.ler_ficha(ficha("Teste"), "t.md")) == "ileso", "com PV cheio: ileso")


def conferir_ficha_criada(f):
    """Uma ficha sorteada no criar-ficha.html: devolve a lista do que está fora das regras de criação."""
    p = []
    c = {x["nome"]: x["valor"] for x in f["caracteristicas"]}
    if len(c) != 8 or any(not 1 <= v <= 99 for v in c.values()):
        p.append(f"características {c}")
        return p
    if f["pv"] != {"max": (c["CON"] + c["TAM"]) // 10, "atual": (c["CON"] + c["TAM"]) // 10}:
        p.append(f"PV {f['pv']} (CON+TAM)/10")
    if f["san"]["atual"] != c["POD"] or f["san"]["inicial"] != c["POD"]:
        p.append(f"Fé {f['san']} ≠ POD {c['POD']}")
    if f["pm"] is not None:
        p.append(f"Pontos de Magia {f['pm']} numa mesa sem magia")
    if not 1 <= (f["sorte"]["atual"] or 0) <= 99:
        p.append(f"Sorte {f['sorte']}")
    if f["lesao"] or f["morrendo"] or f["inconsciente"]:
        p.append("nasce ferido")
    per = {x["nome"]: x["valor"] for x in f["pericias"]}
    if not per or any(not 0 <= v <= 99 for v in per.values()):
        p.append("perícias fora de 0-99")
    if "Mythos de Cthulhu" in per or "Armas de Fogo (Pistolas)" in per:
        p.append("perícia de outra mesa na ficha")
    if per.get("Esquivar") is not None and per["Esquivar"] < c["DES"] // 2:
        p.append(f"Esquivar {per['Esquivar']} abaixo de DES/2")
    if not dict(f["cabecalho"]).get("Ocupação"):
        p.append("sem ocupação")
    return p
