/* Evolução do personagem e catálogo ilustrado: o que é deste jogo (Eventos Finais). A tela é do motor (catalogo.js).
   Aqui não se compram níveis: a perícia usada com sucesso ganha uma marca, e na fase de desenvolvimento (que o Narrador abre no
   fim de cada etapa) cada marca vira uma rolagem. Os dados rolam no servidor (sistema.py: evoluir). */
window.EVOLUCAO = (() => {
  /* ocup: as mesmas ocupações do criar-ficha.html (sk: perícia fixa, "X (*)" = à escolha, um/inter/qq/de = escolhas) */
  const DADOS = /*DADOS*/{
    "ocup":[
      {"id":"agricultor","n":"Agricultor","nc":[9,40],"f":[2,["DES","FOR"]],"sk":["Arte/Ofício (Trabalhos do Campo)","Consertos Mecânicos","Dirigir Automóveis",{"inter":1},"Mundo Natural","Operar Maquinário Pesado","Rastrear",{"qq":1}]},
      {"id":"advogado","n":"Advogado","nc":[30,80],"f":[4],"sk":["Contabilidade","Direito",{"inter":2},"Psicologia","Pesquisa",{"qq":2}]},
      {"id":"aposentado","n":"Aposentado","nc":[9,50],"f":[4],"sk":["Arte/Ofício (*)","Escrituras","História",{"inter":1},"Mundo Natural","Psicologia",{"qq":2}]},
      {"id":"assistente","n":"Assistente Social","nc":[9,30],"f":[2,["APA","POD"]],"sk":["Direito","Escutar",{"inter":2},"Primeiros Socorros","Psicologia",{"qq":2}]},
      {"id":"caminhoneiro","n":"Caminhoneiro","nc":[9,30],"f":[2,["DES","FOR"]],"sk":["Consertos Mecânicos","Dirigir Automóveis","Encontrar",{"inter":1},"Navegação","Operar Maquinário Pesado",{"qq":2}]},
      {"id":"colportor","n":"Colportor (vendedor de livros)","nc":[0,20],"f":[2,["APA","POD"]],"sk":["Escrituras","Escutar",{"inter":2},"Navegação","Psicologia",{"qq":2}]},
      {"id":"comerciante","n":"Comerciante","nc":[20,60],"f":[2,["APA"]],"sk":["Avaliação","Contabilidade",{"inter":2},"Psicologia",{"qq":3}]},
      {"id":"enfermeiro","n":"Enfermeiro","nc":[9,40],"f":[4],"sk":["Ciência (Farmácia)","Escutar","Medicina",{"inter":1},"Primeiros Socorros","Psicologia",{"qq":2}]},
      {"id":"engenheiro","n":"Engenheiro","nc":[30,60],"f":[4],"sk":["Ciência (Engenharia)","Consertos Elétricos","Consertos Mecânicos","Eletrônica","Informática","Operar Maquinário Pesado",{"qq":2}]},
      {"id":"estudante","n":"Estudante","nc":[5,20],"f":[4],"sk":["Informática","Língua Nativa","Outra Língua (*)","Pesquisa",{"inter":1},{"qq":3}]},
      {"id":"jornalista","n":"Jornalista","nc":[9,40],"f":[4],"sk":["Arte/Ofício (Fotografia)","História","Informática","Língua Nativa",{"inter":1},"Pesquisa","Psicologia",{"qq":1}]},
      {"id":"mecanico","n":"Mecânico","nc":[9,30],"f":[2,["DES","FOR"]],"sk":["Consertos Elétricos","Consertos Mecânicos","Dirigir Automóveis","Eletrônica",{"inter":1},"Operar Maquinário Pesado",{"qq":2}]},
      {"id":"medico","n":"Médico","nc":[30,80],"f":[4],"sk":["Ciência (Biologia)","Ciência (Farmácia)","Medicina","Outra Língua (*)","Primeiros Socorros","Psicologia",{"qq":2}]},
      {"id":"militar","n":"Militar","nc":[20,60],"f":[2,["DES","FOR"]],"sk":["Esquivar","Furtividade","Lutar (Briga)","Navegação",{"inter":1},"Sobrevivência (*)",{"qq":2}]},
      {"id":"musico","n":"Músico","nc":[9,30],"f":[2,["DES","POD"]],"sk":["Arte/Ofício (Instrumento)","Escutar",{"inter":1},"Psicologia",{"qq":4}]},
      {"id":"obreiro","n":"Obreiro Bíblico","nc":[0,30],"f":[2,["APA","POD"]],"sk":["Discernimento","Escrituras","História",{"inter":2},"Psicologia",{"qq":2}]},
      {"id":"policial","n":"Policial","nc":[9,40],"f":[2,["DES","FOR"]],"sk":["Direito","Encontrar",{"inter":1},"Lutar (Briga)","Primeiros Socorros","Psicologia","Dirigir Automóveis",{"qq":1}]},
      {"id":"professor","n":"Professor","nc":[20,60],"f":[4],"sk":["História","Língua Nativa","Outra Língua (*)","Pesquisa","Psicologia",{"qq":3}]},
      {"id":"programador","n":"Programador","nc":[20,70],"f":[4],"sk":["Consertos Elétricos","Eletrônica","Encontrar","Informática",{"inter":1},"Pesquisa",{"qq":2}]}],
    "inicial":[["Arremessar",20],["Arte/Ofício",5,""],["Avaliação",5],["Charme",15],["Chaveiro",1],["Ciência",1,""],["Consertos Elétricos",10],["Consertos Mecânicos",10],["Contabilidade",5],["Direito",5],["Dirigir Automóveis",20],["Discernimento",5],["Disfarce",5],["Eletrônica",1],["Encontrar",25],["Escalar",20],["Escrituras",10],["Escutar",20],["Esquivar","DES"],["Furtividade",20],["História",5],["Informática",5],["Intimidação",15],["Lábia",5],["Língua Nativa","EDU"],["Outra Língua",1,""],["Lutar",25,"Briga"],["Medicina",1],["Mundo Natural",10],["Natação",20],["Navegação",10],["Operar Maquinário Pesado",1],["Persuasão",10],["Pesquisa",20],["Primeiros Socorros",30],["Psicologia",10],["Rastrear",10],["Recursos",0],["Religiões e Seitas",5],["Saltar",20],["Sobrevivência",10,""]],
    "pericias":{"Conhecimento":"Um assunto fora do comum: escreva qual.","Hipnose":"Acalmar alguém e trazer lembranças de volta.","Leitura Labial":"Entender uma conversa só de olhar.","Treinar Animais":"Ensinar e acalmar bichos.","Mergulho":"Trabalhar debaixo da água.","Demolições":"Montar e desarmar explosivos.","Artilharia":"Disparar canhões e morteiros.","Arremessar":"Atirar objetos com precisão.","Arte/Ofício":"Uma arte ou ofício: escreva qual (Marcenaria, Costura, Culinária, Fotografia...).","Avaliação":"Estimar o valor de um objeto (útil para trocas, quando não se pode comprar nem vender).","Charme":"Conquistar pela simpatia.","Chaveiro":"Abrir fechaduras.","Ciência":"Uma ciência: escreva qual (Biologia, Química, Farmácia...).","Consertos Elétricos":"Consertar aparelhos elétricos.","Consertos Mecânicos":"Consertar máquinas e trancas simples.","Contabilidade":"Ler contas e achar dinheiro escondido.","Direito":"Leis, processos e tribunais.","Dirigir Automóveis":"Dirigir sob pressão (fugas, estradas ruins).","Discernimento":"Perceber enganos: milagres falsos, aparições, mentiras bem contadas, manipulação. Antes do teste de Fé diante de um engano.","Disfarce":"Parecer outra pessoa.","Eletrônica":"Circuitos, rádios, celulares.","Encontrar":"Achar pistas e coisas escondidas. Muito usada.","Escalar":"Subir paredes e encostas.","Escrituras":"Conhecer o texto e as profecias: achar a resposta, consolar, explicar o que está acontecendo.","Escutar":"Ouvir e entender sons. Muito usada.","Esquivar":"Escapar de golpes. Começa com a metade da DES.","Furtividade":"Mover-se sem ser notado. Essencial na fuga.","História":"Fatos e o passado de lugares e pessoas.","Informática":"Computadores, redes, registros digitais (e como sumir deles).","Intimidação":"Assustar e coagir.","Lábia":"Enganar com conversa rápida.","Língua Nativa":"A língua materna. Começa com a EDU.","Outra Língua":"Outra língua: escreva qual.","Lutar":"Corpo a corpo. Briga cobre socos, facas e porretes.","Medicina":"Tratar ferimentos e doenças (+1D3 PV).","Mundo Natural":"Plantas, animais, o tempo: viver da terra.","Natação":"Nadar.","Navegação":"Achar o caminho, também sem GPS.","Operar Maquinário Pesado":"Tratores e máquinas pesadas.","Persuasão":"Convencer com argumentos e tempo.","Pesquisa":"Achar informação em arquivos, bibliotecas e na internet.","Primeiros Socorros":"+1 PV e estabilizar quem está morrendo.","Psicologia":"Ler as pessoas e perceber mentiras.","Rastrear":"Seguir rastros.","Recursos":"Dinheiro e posição. Compra-se com os pontos da ocupação, dentro da faixa dela. No tempo de angústia, perde o valor no comércio oficial.","Religiões e Seitas":"Conhecer as religiões, os movimentos e o espiritismo (e as suas práticas).","Saltar":"Pular e cair sem se machucar.","Sobrevivência":"Viver num lugar hostil: escreva qual (mata, montanha, cidade em ruínas...)."},
    "familias":[
      ["Fé e verdade","Conhecer, explicar e não se deixar enganar.","livro",["Escrituras","Discernimento","Religiões e Seitas","História"]],
      ["Investigar","Achar o que está escondido.","olho",["Encontrar","Escutar","Pesquisa","Rastrear","Informática","Avaliação","Contabilidade","Direito"]],
      ["Conversar","Lidar com gente.","voz",["Psicologia","Persuasão","Charme","Lábia","Intimidação","Língua Nativa","Outra Língua","Leitura Labial"]],
      ["Cuidar","Manter as pessoas vivas.","cura",["Primeiros Socorros","Medicina","Ciência"]],
      ["Fuga","Sair a tempo e sem ser visto.","sombra",["Furtividade","Navegação","Dirigir Automóveis","Disfarce","Chaveiro"]],
      ["Corpo","Subir, nadar, escapar e aguentar.","corpo",["Esquivar","Escalar","Saltar","Natação","Arremessar","Lutar","Mergulho"]],
      ["Viver com pouco","Terra, ofício e conserto.","folha",["Sobrevivência","Mundo Natural","Arte/Ofício","Consertos Mecânicos","Consertos Elétricos","Eletrônica","Operar Maquinário Pesado","Treinar Animais","Recursos"]]],
    "nunca":["Recursos"]}/*FIM*/;
  const VISUAL = [
    {"id":"agricultor","cor":"#7f8a4c","texto":"Vive da terra e conhece o tempo.","bom":"Produzir comida e abrigar gente longe da cidade.","img":"a Brazilian farmer with a straw hat and lantern in a small vegetable garden at dawn, hills and a wooden house"},
    {"id":"advogado","cor":"#6f7f95","texto":"Defende pessoas quando as leis apertam.","bom":"Proteger perseguidos e entender os decretos.","img":"a lawyer in a simple dark suit holding case files on courthouse steps, protest banners blurred behind, evening light"},
    {"id":"aposentado","cor":"#a5834d","texto":"Já viu muita coisa e tem tempo para ouvir.","bom":"Aconselhar, lembrar e ensinar as Escrituras.","img":"a kind elderly retiree with a worn open book on a porch, warm lamp light, grandchildren's drawings on the wall"},
    {"id":"assistente","cor":"#b0708a","texto":"Cuida de famílias que ninguém vê.","bom":"Achar ajuda e acalmar conflitos.","img":"a social worker with a backpack kneeling to talk to a child in a crowded shelter, warm light, blankets"},
    {"id":"caminhoneiro","cor":"#7d6a55","texto":"Cruza o país e conhece cada desvio.","bom":"Transportar gente e escapar das barreiras.","img":"a truck driver leaning on an old truck at night on a mountain road, headlights in the fog, families hidden in the back"},
    {"id":"colportor","cor":"#b0935a","texto":"Vende livros de porta em porta.","bom":"Falar com estranhos e abrir corações.","img":"a traveling bookseller with a worn case of books at a doorstep, small town street at golden hour"},
    {"id":"comerciante","cor":"#8b7a4a","texto":"Compra, vende e conhece todo mundo.","bom":"Negociar e arranjar o que falta.","img":"a shopkeeper behind the counter of a half-empty grocery store handing bread to a neighbor, dim light"},
    {"id":"enfermeiro","cor":"#7a9a9a","texto":"Cuida de quem sofre, em qualquer hora.","bom":"Tratar feridos e manter a calma.","img":"a nurse in scrubs holding a flashlight in a makeshift clinic by candlelight, tired but gentle eyes"},
    {"id":"engenheiro","cor":"#64808f","texto":"Resolve problemas com cálculo e ferramenta.","bom":"Montar abrigos, energia e água.","img":"an engineer adjusting a small water wheel generator beside a forest refuge, rolled plans, morning mist"},
    {"id":"estudante","cor":"#5f86a8","texto":"Aprende rápido e faz perguntas difíceis.","bom":"Pesquisar, traduzir e juntar os amigos.","img":"a young adult university student with headphones around the neck and a notebook, night bus window with city lights"},
    {"id":"jornalista","cor":"#a2794c","texto":"Conta o que querem esconder.","bom":"Descobrir a verdade e registrar provas.","img":"a journalist with a camera and press vest in a tense city square at dusk, giant screens glowing behind"},
    {"id":"mecanico","cor":"#8a7350","texto":"Faz qualquer motor voltar a funcionar.","bom":"Manter a fuga em movimento.","img":"a mechanic with oil-stained hands repairing a van in a dim garage, sparks and a hanging lamp"},
    {"id":"medico","cor":"#5f8a7b","texto":"Trata doenças quando faltam remédios.","bom":"Salvar vidas nas pragas e na fuga.","img":"a doctor with a stethoscope and a worn bag walking through a field camp at sunrise, compassionate look"},
    {"id":"militar","cor":"#6b7350","texto":"Obedeceu ordens até uma delas pesar demais.","bom":"Proteger sem ferir e abrir caminho.","img":"a soldier who has lowered the weapon, removing a helmet at a mountain checkpoint, first light of dawn on the face"},
    {"id":"musico","cor":"#8b5f9a","texto":"Canta quando os outros perdem a coragem.","bom":"Consolar e reunir as pessoas.","img":"a musician playing an acoustic guitar for a small group around candles in a hidden cellar, hopeful faces"},
    {"id":"obreiro","cor":"#c0a35c","texto":"Ensina a Bíblia de casa em casa.","bom":"Explicar profecias e perceber enganos.","img":"a Bible worker with an open book and a small lamp teaching a family at a kitchen table, night outside"},
    {"id":"policial","cor":"#4f6687","texto":"Jurou proteger e agora precisa escolher.","bom":"Conhecer as regras do outro lado.","img":"a police officer at a crossroads at night, badge in hand, patrol lights reflecting on wet asphalt, conflicted look"},
    {"id":"professor","cor":"#8a6f55","texto":"Ensina, mesmo quando mudam os livros.","bom":"Explicar, pesquisar e guardar a memória.","img":"a teacher in a quiet classroom at dusk with banned books in a box, chalkboard, warm light through the window"},
    {"id":"programador","cor":"#4d8f86","texto":"Entende as redes que vigiam todo mundo.","bom":"Sumir dos registros e avisar os outros.","img":"a programmer in a dark room lit by a laptop, surveillance map projected on the wall, hand unplugging a cable"}];
  const norm = s => String(s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
  const slug = s => norm(s).replace(/ /g, "-").slice(0, 40);
  const raiz = n => n.replace(/\s*\(.*$/, "");                                              /* "Ciência (Química)" -> "Ciência" */
  const nunca = n => DADOS.nunca.includes(raiz(n));
  const dica = n => DADOS.pericias[raiz(n)] || "Uma perícia anotada pelo Narrador.";
  const chance = v => Math.max(100 - v, 5);
  const GRUPO = { inter: "Charme, Lábia, Intimidação ou Persuasão", qq: "quaisquer perícias: um hobby, uma época, um talento" };

  const PONTOS = f => `EDU × ${f[0]}${f[1] ? ` + ${f[1].join(" ou ")} × 2` : ""}`;
  const ITENS = DADOS.ocup.map(o => ({ ...VISUAL.find(v => v.id === o.id), nome: o.n, grupo: "Ocupações", o }));
  const radical = w => w.replace(/(as|os|es|a|o|e)$/, ""), palavras = s => norm(String(s).replace(/\([^)]*\)/g, " ")).split(" ").filter(w => w && !/^(d[aeo]s?|do|membro)$/.test(w)).map(radical);
  function ocupacaoDe(t) {                                   /* "Professora de Filosofia" -> professor; a mais completa ganha */
    const p = palavras(t);
    return ITENS.filter(i => palavras(i.nome).every(w => p.includes(w))).sort((a, b) => palavras(b.nome).length - palavras(a.nome).length || p.indexOf(palavras(a.nome)[0]) - p.indexOf(palavras(b.nome)[0]))[0] || null;
  }
  const daFicha = f => ((f && f.pericias) || []).map(p => ({ nome: p.nome, base: p.base, valor: p.valor, marcada: !!p.marcada && !nunca(p.nome) && !p.sem_marca }));
  const iniciais = () => DADOS.inicial.map(([n, b, e]) => ({ nome: n + (e ? ` (${e})` : ""), base: typeof b === "number" ? b : 0, valor: typeof b === "number" ? b : 0, marcada: false }));
  function ler(f) {
    const cab = Object.fromEntries((f && f.cabecalho) || []), item = ocupacaoDe(cab["Ocupação"]), pericias = f ? daFicha(f) : iniciais(), m = pericias.filter(p => p.marcada).length;
    return { nome: f ? f.nome : "", item: item ? item.id : "", meus: item ? [{ id: item.id, rotulo: "sua ocupação" }] : [], ocupacao: cab["Ocupação"] || "", pericias, san: f && f.san ? f.san.atual : 0, mestres: [], feitos: {},
             recurso: f ? (m ? `${m} ${m === 1 ? "perícia marcada" : "perícias marcadas"}` : "nenhuma perícia marcada") : "" };
  }
  const k = n => "p|" + n, rolavel = (eu, p) => p.marcada && !(eu.feitos || {})[k(p.nome)];
  /* os dados só rolam no servidor: aqui, a marca sai e o valor fica por saber */
  const simular = (eu, up) => ({ ...eu, pericias: eu.pericias.map(p => (up.k === "todas" ? rolavel(eu, p) : k(p.nome) === up.k) ? { ...p, marcada: false, vai: true } : p) });

  /* ---------- a árvore ---------- */
  function noPericia(eu, p, extra) {
    const treinada = p.valor > p.base || !!p.vai, marcada = rolavel(eu, p), up = { k: k(p.nome), nome: `Rolar ${p.nome} (${p.valor}%)` };
    const estado = marcada ? "pode" : nunca(p.nome) ? "outro" : treinada ? "tem" : "falta";
    return { id: "p-" + slug(p.nome), nome: p.nome, icone: (DADOS.familias.find(f => f[3].includes(raiz(p.nome))) || [0, 0, "estrela"])[2], rotulo: p.valor + "%" + (p.vai ? " · vai rolar" : ""), texto: dica(p.nome) + (extra ? " " + extra : ""), pagina: 6, custo: "", estado, up, ...(marcada ? { botao: `Rolar a melhoria de ${p.nome}` } : {}),
             requisito: marcada ? `Marcada. Role 1D100: passando de ${p.valor} (ou acima de 95), soma 1D10. Chance de ${chance(p.valor)}%.`
               : nunca(p.nome) ? "Nunca ganha marca: só muda pela história, com o Narrador." : p.marcada ? "Você já rolou esta perícia nesta fase." : `${treinada ? `Treinada (o valor inicial é ${p.base}%). ` : "Ainda no valor inicial. "}Use com sucesso em jogo, sem dado de bônus, para ganhar a marca.` };
  }
  const aviso = (nome, texto, i) => ({ id: "e-" + slug(nome) + "-" + i, nome, rotulo: "à escolha", texto, custo: "", icone: "estrela", estado: "outro", requisito: "Escolhe-se na criação do personagem." });
  /* três colunas que descem da raiz, com as perícias mais altas em cima: a luz corre até onde você treinou */
  function constelacao(raizNo, filhos) {
    const ordem = { pode: 0, tem: 1, falta: 2, outro: 3 }, l = [...filhos].sort((a, b) => ordem[a.estado] - ordem[b.estado] || parseInt(b.rotulo) - parseInt(a.rotulo) || 0), n = Math.min(3, l.length), sai = [raizNo];
    for (let c = 0; c < n; c++) for (let i = c; i < l.length; i += n) sai.push({ ...l[i], de: [i < n ? raizNo.id : l[i - n].id] });
    return sai;
  }
  function pericia(eu, nome) {                               /* a perícia da ficha com este nome, ou a primeira especialização dela */
    const alvo = nome.replace(/ \(\*\)$/, ""), achadas = eu.pericias.filter(p => norm(p.nome) === norm(alvo) || (nome.endsWith("(*)") && raiz(p.nome) === alvo));
    return achadas.sort((a, b) => b.valor - a.valor)[0] || null;
  }
  function daOcupacao(eu, o) {
    const nos = [], por = nome => { const p = pericia(eu, nome); if (p && !nos.some(n => n.nome === p.nome)) nos.push(noPericia(eu, p)); else if (!p) nos.push({ ...aviso(nome.replace(" (*)", ""), dica(nome) + (nome.endsWith("(*)") ? " Você escolhe qual." : ""), nos.length), rotulo: "não está na ficha", requisito: "Esta perícia não está na sua ficha. O Narrador pode acrescentá-la com o valor inicial." }); };
    o.sk.forEach((s, i) => { if (typeof s === "string") por(s); else if (s.um) s.um.forEach(por); else if (s.inter) nos.push(aviso(`${s.inter} ${s.inter > 1 ? "interpessoais" : "interpessoal"}`, `Você escolhe ${s.inter}: ${GRUPO.inter}.`, i));
      else if (s.qq) nos.push(aviso(`${s.qq} à sua escolha`, `Você escolhe ${s.qq}, ${GRUPO.qq}.`, i)); else if (s.de) nos.push(aviso(`${s.n} desta lista`, `Você escolhe ${s.n}: ${s.de.join(", ").replace(/ \(\*\)/g, "")}.`, i)); });
    return nos;
  }
  function ramos(id, eu) {
    const item = ITENS.find(x => x.id === id), g = [], minha = !id || id === eu.item, marcadas = eu.pericias.filter(p => rolavel(eu, p)), vao = eu.pericias.filter(p => p.vai), fase = [...marcadas, ...vao], n = marcadas.length;
    const rs = [];
    if (minha) rs.push({ nome: "Aprender com o que viveu", texto: "Fase de desenvolvimento: no fim de cada etapa, as perícias marcadas vão aos dados.", pagina: 9, nos: constelacao(
      { id: "todas", nome: fase.length ? "Rolar todas" : "Sem marcas", rotulo: n ? `${n} ${n === 1 ? "marcada" : "marcadas"}` : vao.length ? `${vao.length} ${vao.length === 1 ? "vai" : "vão"} rolar` : "por enquanto", icone: "estrela", forma: "maior", texto: "Cada perícia marcada rola 1D100: passando do valor dela (ou acima de 95), sobe 1D10. Chegando a 90%, você ganha 2D6 de Fé. Depois, as marcas se apagam.", pagina: 9, custo: "", de: [],
        estado: n ? "pode" : vao.length ? "tem" : "falta", up: { k: "todas", nome: `Rolar ${n} ${n === 1 ? "perícia marcada" : "perícias marcadas"}` }, ...(n ? { botao: "Rolar todas as marcadas" } : {}), requisito: fase.length ? fase.map(p => `${p.nome} ${p.valor}%`).join(", ") + "." : "Use perícias com sucesso em jogo para ganhar marcas." }, fase.map(p => noPericia(eu, p))) });
    if (item) rs.push({ nome: item.nome, texto: item.texto, pagina: 5, nota: minha ? "sua ocupação" : "", nos: constelacao({ id: "ocup-" + item.id, nome: item.nome, rotulo: "ocupação", icone: "pessoas", forma: "maior", texto: `${item.texto} ${item.bom}`, pagina: 5, custo: "", de: [], estado: minha ? "tem" : "outro",
      requisito: minha ? "É a sua ocupação." : "A ocupação se escolhe na criação do personagem." }, daOcupacao(eu, item.o)) });
    g.push({ titulo: minha ? (item ? "Agora e a sua ocupação" : "Agora") : item.nome, ramos: rs });
    if (minha) {
      const usadas = new Set(), fam = DADOS.familias.map(([nome, texto, icone, lista]) => { const l = lista.flatMap(n => eu.pericias.filter(p => raiz(p.nome) === n)); l.forEach(p => usadas.add(p)); return { nome, texto, icone, l }; });
      const resto = eu.pericias.filter(p => !usadas.has(p)); if (resto.length) fam.push({ nome: "Outras", texto: "Perícias que o Narrador acrescentou.", icone: "estrela", l: resto });
      g.push({ titulo: "Todas as perícias", ramos: fam.filter(f => f.l.length).map(f => { const t = f.l.filter(p => p.valor > p.base).length; return { nome: f.nome, texto: f.texto, pagina: 6, icone: f.icone, nos: constelacao({ id: "f-" + slug(f.nome), nome: f.nome, rotulo: `${t} de ${f.l.length}`, forma: "maior", icone: f.icone, texto: f.texto, pagina: 6, custo: "", de: [], estado: t ? "tem" : "falta", requisito: t ? `Você treinou ${t} ${t === 1 ? "perícia" : "perícias"} deste grupo.` : "Você ainda não treinou nada aqui." }, f.l.map(p => noPericia(eu, p))) }; }) });
    }
    return g;
  }

  return {
    aba: "EVOLUÇÃO", plural: "Ocupações", singular: "ocupação", itens: ITENS, dados: DADOS, ler, ramos, simular, unidade: ["escolha", "escolhas"], verOutro: "Ver outra ocupação",
    saldo: (antes, depois) => { const n = antes.pericias.filter((p, i) => p.marcada && !depois.pericias[i].marcada).length; return `${n} ${n === 1 ? "perícia vai" : "perícias vão"} aos dados.`; },
    festa: "Resultado dos dados", semVolta: "Os dados rolam agora, e vale o que sair. A marca de cada perícia rolada se apaga.", nadaAgora: "Nenhuma perícia marcada. Use as suas com sucesso em jogo.",
    resumoMenu: "Perícias, marcas e ocupações",
    comoGastar: "As linhas só juntam perícias parecidas: nenhuma depende da outra. Com o Narrador, no fim de cada etapa: recuperação de Fé e de Sorte (p. 8).",
    legenda: { tem: "treinada", pode: "marcada: pode rolar", falta: "no valor inicial", outro: "só na criação ou com o Narrador" },
    detalhes: c => [["Bom para", c.bom], ["Perícias", c.o.sk.map(s => typeof s === "string" ? { nome: s.replace(" (*)", " (à escolha)"), dica: dica(s) } : s.um ? { nome: s.um.join(" ou "), dica: "Uma das duas." } : s.inter ? { nome: `${s.inter} ${s.inter > 1 ? "interpessoais" : "interpessoal"}`, dica: `À escolha: ${GRUPO.inter}.` } : s.qq ? { nome: `${s.qq} à escolha`, dica: `Você escolhe ${s.qq}, ${GRUPO.qq}.` } : { nome: `${s.n} entre ${s.de.length}`, dica: s.de.join(", ").replace(/ \(\*\)/g, "") })],
      ["Pontos de perícia", PONTOS(c.o.f)], ["Recursos inicial", `${c.o.nc[0]} a ${c.o.nc[1]}`], ...(c.o.era ? [["Época", "só na era moderna"]] : [])],
    /* o pedido inicial de cada ilustração (em inglês, que os dois geradores entendem melhor). Arte original, um estilo só. */
    pedido: c => `Full-length character portrait: ${c.img}. Style: cinematic painterly illustration, near-future world in crisis, dramatic chiaroscuro, candlelight and dawn light against deep night blues, hopeful yet tense, subtle film grain, single main figure, vertical composition, no text, no letters, no watermark.`,
  };
})();
