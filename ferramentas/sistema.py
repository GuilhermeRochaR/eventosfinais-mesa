#!/usr/bin/env python3
"""
O que esta mesa tem de próprio do SISTEMA DE JOGO: Eventos Finais, um RPG original de fé e resistência no fim dos
tempos (testes percentuais no estilo do Chamado de Cthulhu, com Fé no lugar da Sanidade).

Todas as mesas usam o mesmo MOTOR (interface, modo grupo, voz, trilha, notas, itens, combate, atualização, testes).
Tudo o que muda de um jogo para outro fica em poucos arquivos:
  ferramentas/sistema.py      este: nomes, textos, leitura da ficha, climas da trilha, prompts de criação
  ferramentas/sistema.js      ficha no painel, resumo no celular e o desenho dos dados na interface
  ferramentas/sistema.css     cores e fontes da interface
  ferramentas/glossario.js    explicações ao passar o mouse
  ferramentas/rolar.py        os dados do sistema
  ferramentas/criar-ficha.html, personagens/ficha-modelo.md, regras/, modelos/, CLAUDE.md, testes/sistema_teste.py
O resto é igual em todas as mesas (veja sincronizar_motor.py na pasta RPG).
"""
import pathlib
import random
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ficha_md  # noqa: E402  mudanças pequenas e exatas na ficha

ID = "eventosfinais"
NOME = "Eventos Finais"
NOME_COMPLETO = "Eventos Finais (fé e resistência no fim dos tempos)"
MESA = "Mesa de Eventos Finais"
TITULO = "EVENTOS FINAIS"                # topo da interface
REPO = "eventosfinais-mesa"              # nome do repositório (User-Agent das consultas ao GitHub)
PORTA = 8772                             # porta da interface (cada sistema tem a sua: dá para abrir duas mesas)

# estado-atual.md: o campo de tempo da cena e como ele aparece no painel
CAMPO_TEMPO = "Data e hora no jogo"
ROTULO_TEMPO = "Quando"
CAMPOS_CENA = ("Sessão atual", CAMPO_TEMPO, "Local", "Fase", "Clima e luz", "Voz", "Trilha sonora")

# o que aparece ao lado do nome do personagem nas listas de fichas
CAMPO_DESTAQUE = "Ocupação"

# um personagem por jogador em cada crônica: outro só depois que o atual sai de jogo de vez
# (morte, ou apostasia: com Fé zero o personagem desiste e passa para o outro lado; vira personagem do Narrador)
FIM_PERSONAGEM = "morte ou apostasia"
MORTE = re.compile(r"^[\s\-*]*Situa[çc][ãa]o\s*:\s*\**\s*(morto|morta|morte|morreu|apostat|apóstata|apostasia|"
                   r"abandonou a fé|desistiu da fé)", re.I | re.M)

# o que o jogador marca junto com a ação (caixinhas 🍀 e 💪), escrito para o Narrador
OPCAO_1_SIM = "se falhar por pouco, gasta Sorte para passar"
OPCAO_1_NAO = "não gasta Sorte"
OPCAO_2_SIM = "se falhar, força o teste: prenuncie o risco e role de novo"

# senha do modo grupo: duas palavras do clima do jogo + número
PALAVRAS_SENHA = ["lamparina", "aurora", "monte", "refúgio", "selo", "trombeta", "vigília", "oliveira", "rocha",
                  "estrela", "fonte", "cedro"]

# ilustrações
ESTILO_IMAGEM = ("cinematic painterly illustration, near-future world in crisis, dramatic chiaroscuro, candlelight and "
                 "dawn light against deep night blues, hopeful yet tense atmosphere, subtle film grain, no text, no letters")
GENERO_DESENHO = "ilustração cinematográfica de drama e esperança (luz de vela contra a noite)"
TOM_IMAGEM = "cor"     # ilustrações na tela: "pb" (preto e branco), "sepia" (gravura antiga) ou "cor" (como vieram)

# microfone (Whisper): termos do jogo para ele acertar a grafia
VOCABULARIO = ("Eventos Finais, Narrador, Fé, Abalo, crise de fé, Discernimento, Escrituras, Sorte, Remanescente, "
               "Concordata, Sé Universal, Pacto das Nações, Decreto do Dia Comum, Marca do Pacto, Selo, sábado, "
               "Grande Impostor, chuva serôdia, Alto Clamor, Sacudidura, fim da graça, pragas, livramento, "
               "Encontrar, Escutar, Esquivar, Lábia, Charme, Persuasão, Furtividade.")

# trilha sonora: climas (uma pasta cada em ferramentas/trilha/) e a reserva de quem estiver vazio
CLIMAS = ("calmo", "misterio", "tensao", "medo", "perseguicao", "viagem", "refugio", "combate", "triste", "natureza",
          "cidade", "sagrado", "horror", "revelacao")
RESERVA_TRILHA = {"perseguicao": "tensao", "viagem": "natureza", "refugio": "calmo", "combate": "perseguicao",
                  "medo": "tensao", "horror": "medo", "tensao": "misterio", "cidade": "calmo", "natureza": "calmo",
                  "triste": "calmo", "sagrado": "calmo", "revelacao": "sagrado"}
CLIMA_INICIAL = "misterio"

# criação de personagem conversando com o Narrador
ESTILOS_CRIACAO = {
    "rapido": ("RÁPIDO, por perguntas: faça de 8 a 10 perguntas curtas e situacionais (dilemas de fé, de família, de "
               "coragem), UMA por vez, cada uma com 3 ou 4 respostas numeradas (e a opção de responder com as próprias "
               "palavras). Das respostas, deduza a ocupação, a idade, onde ficam as características mais altas e as "
               "perícias. As características vêm dos dados (`py -3.12 ferramentas/rolar.py caracteristicas --jogador "
               "\"Nome\"`) ou do método rápido (40, 50, 50, 50, 60, 60, 70, 80), à escolha do jogador. No fim mostre a "
               "ficha proposta, explique em poucas linhas por que cada escolha saiu assim e pergunte se o jogador quer "
               "trocar algo antes de salvar."),
    "detalhado": ("DETALHADO, passo a passo (regras/livro.txt, \"Criação de personagem\"): características (rolar, "
                  "trocar de lugar ou 460 pontos); idade e seus modificadores; atributos derivados (PV, Fé, MOV, Dano "
                  "Extra, Corpo, Sorte); ocupação, pontos ocupacionais e Recursos; interesses pessoais (INT×2); "
                  "antecedentes (a fé e as convicções, pessoas significativas, conexão-chave); equipamento. Em cada "
                  "passo, ofereça várias opções com uma frase sobre cada uma, explique as regras em palavras simples e "
                  "deixe o jogador decidir. Um passo por mensagem. Toda rolagem passa pelo rolar.py."),
}
CRIACAO_REGRAS = ("a ficha de personagem de Eventos Finais, pelas regras de criação de regras/livro.txt "
                  "(quadro-resumo em regras/resumo.md; modelo em personagens/ficha-modelo.md)")
CRIACAO_CRONICA = "a cidade, a fase dos eventos finais em que a história começa e o tom"
CRIACAO_LIVRE = "QUALQUER ocupação (as da lista ou uma criada com o Narrador, até oito perícias), idade ou origem"

# textos da página (interface.html: %%CHAVE%%)
TEXTOS = {
    "MESA": MESA,
    "TITULO": TITULO,
    "COR_TEMA": "#0e1119",
    "FONTES": "https://fonts.googleapis.com/css2?family=Cormorant+SC:wght@500;600&family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap",
    "OPC1_DICA": "Se a ação pedir um teste e você falhar por pouco, gasta pontos de Sorte para passar. Não vale em "
                 "Sorte, Fé, dano nem em teste forçado; a perícia não ganha marca. Assim o Narrador não precisa perguntar.",
    "OPC1_ROTULO": "🍀 Gasto Sorte",
    "OPC1_CURTO": "🍀 Sorte",
    "OPC1_TITULO": "gasta Sorte se falhar por pouco",
    "OPC1_ICONE": "🍀",
    "OPC2_DICA": "Se a ação pedir um teste e você falhar, força o teste: uma segunda e última tentativa, com mais "
                 "esforço, e um risco pior se falhar de novo. Combate, Sorte e Fé não se forçam.",
    "OPC2_ROTULO": "💪 Forço o teste",
    "OPC2_CURTO": "💪 forçar",
    "OPC2_TITULO": "força o teste se falhar",
    "OPC2_ICONE": "💪",
    "OPC2_LONGO": "se falhar",
    "ESCOLHA_LIVRE": "qualquer ocupação, idade ou origem",
    "ESCOLHA_LIVRE_LONGA": "qualquer ocupação da lista (ou uma criada com o Narrador) vale",
    "ETAPAS_CRIACAO": "características, idade, ocupação, perícias, antecedentes…",
    "EXEMPLO_IDEIA": "Ex.: uma enfermeira que esconde a fé no hospital; um caminhoneiro que leva famílias para o interior; "
                     "um estudante que acabou de conhecer as profecias…",
    "ILUSTRA_CLIMA": "no clima de um drama de luz de vela contra a noite",
    "DUVIDA_EXEMPLO": "como funciona um teste forçado, quando se perde Fé, o que o Discernimento faz",
    "FIM_PERSONAGEM": FIM_PERSONAGEM,
}

# ================================================================ leitura da ficha (personagens/*.md)

def numero(txt):
    m = re.match(r"\s*\$?\s*(-?\d+)", txt or "")
    return int(m.group(1)) if m else None


def linhas_tabela(bloco):
    linhas = []
    for l in bloco.splitlines():
        l = l.strip()
        if not l.startswith("|"):
            continue
        celulas = [c.strip() for c in l.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) or c == "" for c in celulas):
            continue
        linhas.append(celulas)
    return linhas


def separar(md):
    """(topo, {título da seção: corpo}) de uma ficha em Markdown."""
    secoes = {}
    partes = re.split(r"^## +", md, flags=re.M)
    for p in partes[1:]:
        titulo, _, corpo = p.partition("\n")
        secoes[titulo.strip()] = corpo
    return partes[0], secoes


def cabecalho(topo):
    """As linhas "- Chave: valor   - Chave: valor" do topo da ficha, em pares [chave, valor]."""
    cab = []
    for l in topo.splitlines():
        if l.startswith("- "):
            for item in re.split(r"\s{2,}-\s+|\s+-\s+(?=[A-ZÀ-Ú][^:]{0,25}:)", l[2:]):
                k, _, v = item.partition(":")
                if k.strip():
                    cab.append([k.strip(), v.strip()])
    return cab


CARACTERISTICAS = ["FOR", "CON", "TAM", "DES", "APA", "INT", "POD", "EDU"]
NOMES_LONGOS = {"força": "FOR", "constituição": "CON", "tamanho": "TAM", "destreza": "DES", "aparência": "APA",
                "inteligência": "INT", "poder": "POD", "educação": "EDU"}


def ler_caracteristicas(bloco):
    """| FOR | 50 | 25 | 10 | (ou "Força") -> [{nome, valor}] na ordem da ficha oficial.
    Também aceita a linha "FOR 50 · CON 60 · ...". Metade e quinto são recalculados."""
    achadas = {}
    for l in linhas_tabela(bloco):
        nome = NOMES_LONGOS.get(l[0].lower(), l[0].upper())
        if nome in CARACTERISTICAS and len(l) > 1 and numero(l[1]) is not None:
            achadas[nome] = numero(l[1])
    if not achadas:
        for nome, v in re.findall(r"\b(FOR|CON|TAM|DES|APA|INT|POD|EDU)\s*:?\s*(\d+)", bloco):
            achadas[nome] = int(v)
    return [{"nome": n, "valor": achadas[n]} for n in CARACTERISTICAS if n in achadas]


def max_atual(texto, rotulo):
    """"Pontos de Vida máx.: 11   atual: 9" -> {"max": 11, "atual": 9} (atual vazio = igual ao máximo)."""
    m = re.search(rf"{rotulo}[^\n:]*?máx(?:imo|\.)?\s*:?\s*(\d+)(?:[^\n]*?atual\s*:?\s*(\d+))?", texto, re.I)
    if not m:
        return None
    mx = int(m.group(1))
    return {"max": mx, "atual": int(m.group(2)) if m.group(2) else mx}


def sim(texto, rotulo):
    m = re.search(rf"{rotulo}\s*:\s*([^\n-]*)", texto, re.I)
    return bool(m) and bool(re.match(r"\s*(sim|s\b|x\b|\[x\]|marcad)", m.group(1), re.I))


def ler_fe(texto):
    """"Fé inicial: 60   máx.: 99   atual: 55" -> {"inicial", "max", "atual"} (o painel mostra como a barra de Fé)."""
    ini = re.search(r"F[ée][^\n]*?inicial\s*:?\s*(\d+)", texto, re.I)
    mx = re.search(r"F[ée][^\n]*?máx(?:ima|\.)?\s*:?\s*(\d+)", texto, re.I)
    at = re.search(r"F[ée][^\n]*?atual\s*:?\s*(\d+)", texto, re.I)
    if not (ini or mx or at):
        return None
    inicial = int(ini.group(1)) if ini else None
    atual = int(at.group(1)) if at else (inicial or 0)
    return {"inicial": inicial if inicial is not None else atual, "max": int(mx.group(1)) if mx else 99, "atual": atual}


def valor_campo(texto, rotulo):
    m = re.search(rf"{rotulo}\s*:\s*([^\n]*?)(?:\s{{2,}}-|\s+-\s+[A-ZÀ-Ú]|$)", texto, re.I | re.M)
    return m.group(1).strip() if m else ""


def ler_pericias(bloco, caracs):
    """| Escrituras (10) | 12 | x | -> [{nome, base, valor, marcada}].
    "base" é o valor inicial da perícia (Esquivar = metade da DES; Língua Nativa = EDU): o painel esconde as que
    continuam na base."""
    c = {x["nome"]: x["valor"] for x in caracs}
    out = []
    for l in linhas_tabela(bloco)[1:]:
        if not l or not l[0] or len(l) < 2:
            continue
        m = re.match(r"(.+?)\s*\(([^()]*)\)\s*$", l[0])
        nome, base_txt = (m.group(1).strip(), m.group(2)) if m and re.search(r"\d|DES|EDU", m.group(2)) else (l[0], "")
        valor = numero(l[1])
        if valor is None:
            continue
        if "DES" in base_txt:
            base = c.get("DES", 0) // 2
        elif "EDU" in base_txt:
            base = c.get("EDU", 0)
        else:
            base = numero(base_txt) or 0
        marca = l[2].strip().lower() if len(l) > 2 else ""
        out.append({"nome": nome, "base": base, "valor": valor, "marcada": marca in ("x", "✓", "✔", "sim", "[x]"),
                    "sem_marca": marca in ("—", "-")})
    return out


def ler_armas(bloco):
    linhas = linhas_tabela(bloco)
    if not linhas:
        return []
    cab = linhas[0]
    return [dict(zip(cab, l)) for l in linhas[1:] if l and l[0]]


def ler_lista(bloco):
    """"- Chave: valor" -> [[chave, valor]] (só as preenchidas)."""
    out = []
    for l in bloco.splitlines():
        m = re.match(r"\s*-\s*([^:]+):\s*(.*)$", l)
        if m and m.group(2).strip():
            out.append([m.group(1).strip(), m.group(2).strip()])
    return out


def ler_ficha(md, arquivo=""):
    """Ficha em Markdown -> dados para o painel (sistema.js desenha). Sempre com "nome" e "cabecalho"."""
    topo, secoes = separar(md)

    def secao(prefixo):
        for t, c in secoes.items():
            if t.lower().startswith(prefixo.lower()):
                return c
        return ""

    nome = re.search(r"^#\s*(?:Ficha\s*[—-]\s*)?(.+)$", topo, re.M)
    caracs = ler_caracteristicas(secao("Características"))
    at = secao("Atributos")
    sorte = re.search(r"Sorte\s*:?\s*(\d+)", at)
    sorte_ini = re.search(r"Sorte[^\n]*?inicial\s*:?\s*(\d+)", at, re.I)

    extras = {}
    for t in ("Equipamento", "Notas"):
        c = secao(t).strip()
        if c:
            extras[t] = c

    return {
        "arquivo": arquivo,
        "nome": nome.group(1).strip() if nome else arquivo.rsplit(".", 1)[0],
        "cabecalho": cabecalho(topo),
        "caracteristicas": caracs,
        "pv": max_atual(at, "Pontos de Vida"),
        "lesao": sim(at, "Lesão grave"),
        "morrendo": sim(at, "Morrendo"),
        "inconsciente": sim(at, "Inconsciente"),
        "san": ler_fe(at),                       # a Fé (a chave "san" é a que o painel conhece)
        "insanidade": valor_campo(at, "Abalo"),  # abalo temporário ou crise de fé
        "sorte": {"atual": int(sorte.group(1)), "inicial": int(sorte_ini.group(1)) if sorte_ini else None} if sorte else None,
        "pm": None,                              # não há magia neste jogo
        "mov": valor_campo(at, "Movimento"),
        "dx": valor_campo(at, "Dano Extra"),
        "corpo": valor_campo(at, "Corpo"),
        "pericias": ler_pericias(secao("Perícias"), caracs),
        "armas": ler_armas(secao("Combate")),
        "antecedentes": ler_lista(secao("Antecedentes")),
        "financas": ler_lista(secao("Finanças").replace("   - ", "\n- ")),
        "extras": extras,
    }


def estado_ferimento(ficha):
    """Como o personagem está, em poucas palavras, para o painel de combate ("" se a ficha não diz)."""
    f = ficha or {}
    pv = f.get("pv")
    if not pv or pv["max"] <= 0:
        return ""
    if f.get("morrendo"):
        estado = "Morrendo"
    elif f.get("inconsciente") or pv["atual"] <= 0:
        estado = "Inconsciente"
    elif pv["atual"] >= pv["max"] and not f.get("lesao"):
        estado = "ileso"
    else:
        estado = ("Lesão grave · " if f.get("lesao") else "") + f"PV {pv['atual']}/{pv['max']}"
    louco = (f.get("insanidade") or "").strip()
    if louco and not re.match(r"(nenhum|nenhuma|não|nao|-|—)$", louco, re.I):
        estado += " · abalado"
    return estado


# ================================================================ upar pela árvore (aba EVOLUÇÃO)
# A fase de desenvolvimento (p. 9): só quando o Narrador abre (evoluir.py abrir). As mesmas regras de evolucao.js,
# conferidas de novo aqui: é este lado que rola os dados e muda a ficha.

EVOLUIR_MODO = "fase"
EVOLUIR_ESPERA = "As perícias marcadas são roladas na fase de desenvolvimento, que o Narrador abre no fim de cada etapa."
EVOLUIR_SECOES = ("Atributos", "Perícias")
NUNCA_MARCA = ("Recursos",)
_dados = random.SystemRandom()


def _linhas_pericias(md):
    """[(começo, fim, células)] das perícias da ficha."""
    a, b = ficha_md.secao(md, "Perícias")
    out, onde = [], a
    for l in md[a:b].split("\n"):
        if l.strip().startswith("|") and not re.fullmatch(r"[|:\- \t\r]+", l) and l.count("|") >= 4:
            out.append((onde, onde + len(l), l.split("|")))
        onde += len(l) + 1
    return out[1:]


def evoluir(md, escolhas, extras, ctx):
    """Rola a melhoria das perícias marcadas (uma a uma ou "todas"). Devolve (ficha nova, resumo, feitos)."""
    f = ler_ficha(md)
    if extras:
        raise ValueError("Não há nada a escolher além das perícias.")
    nomes = [p["nome"] for p in f["pericias"]]
    marcadas = [p["nome"] for p in f["pericias"] if p["marcada"] and not p["sem_marca"]
                and re.sub(r"\s*\(.*$", "", p["nome"]) not in NUNCA_MARCA and "p|" + p["nome"] not in ctx["feitos"]]
    if not f["pericias"]:
        raise ValueError("A ficha está sem a tabela de Perícias.")
    pedidas = []
    for e in escolhas:
        k = e.get("k")
        if not isinstance(k, str):
            raise ValueError("Escolha desconhecida.")
        if k == "todas":
            novas = [n for n in marcadas if n not in pedidas]
            if not novas:
                raise ValueError("Não há perícia marcada para rolar.")
        elif k.startswith("p|") and k[2:] in nomes:
            n = k[2:]
            if n in pedidas or nomes.count(n) > 1:
                raise ValueError(f"{n} aparece duas vezes: cada perícia rola uma vez só.")
            if n not in marcadas:
                raise ValueError(f"{n} já foi rolada nesta fase." if k in ctx["feitos"] else f"{n} não está marcada: use-a com sucesso em jogo.")
            novas = [n]
        else:
            raise ValueError("Escolha desconhecida.")
        if any(nomes.count(n) > 1 for n in novas):
            raise ValueError("Há uma perícia repetida na ficha: peça ao Narrador para arrumar.")
        pedidas += novas
    if not pedidas:
        raise ValueError("Escolha ao menos uma perícia.")

    resumo, mestria = [], 0
    for n in pedidas:
        valor = f["pericias"][nomes.index(n)]["valor"]
        achadas = [x for x in _linhas_pericias(md) if ler_pericias("| a | b | c |\n" + "|".join(x[2]), f["caracteristicas"])[0]["nome"] == n]
        if len(achadas) != 1:
            ficha_md.recusar(f"a perícia {n}")
        a, b, c = achadas[0]
        d100, novo = _dados.randint(1, 100), valor
        if d100 > valor or d100 > 95:
            novo += _dados.randint(1, 10)
            resumo.append(f"{n}: tirou {d100} contra {valor}, subiu {novo - valor} ({valor}% → {novo}%)")
            mestria += valor < 90 <= novo
        else:
            resumo.append(f"{n}: tirou {d100} contra {valor}, ficou em {valor}%")
        c[2] = re.sub(r"\d+", str(novo), c[2], count=1)
        c[3] = " "
        md = md[:a] + "|".join(c) + md[b:]
    for _ in range(mestria):                     # chegou a 90% ou mais: 2D6 de Fé
        s = ler_ficha(md)["san"]
        ganho = _dados.randint(1, 6) + _dados.randint(1, 6)
        if not s:
            resumo.append(f"Uma perícia chegou a 90%: +{ganho} de Fé (anote com o Narrador)")
            continue
        novo = max(s["atual"], min(s["max"], s["atual"] + ganho))
        md = ficha_md.trocar(md, ficha_md.secao(md, "Atributos"), r"^-[^\n]*?F[ée][^\n]*?atual\s*:?\s*(\d+)", novo, "a Fé")
        resumo.append(f"Uma perícia chegou a 90%: +{novo - s['atual']} de Fé (agora {novo})")
    return md, resumo, ["p|" + n for n in pedidas]
