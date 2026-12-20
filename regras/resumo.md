# Resumo das regras — Eventos Finais

Para consulta rápida. Na dúvida, leia a página de `livro.txt` indicada.

## Testes (p. 7)
- **1D100 igual ou menos** que o valor. Só role com tensão e fracasso interessante. O jogador diz o objetivo.
- **Regular** = valor · **Difícil** = metade · **Extremo** = um quinto. Contra pessoa: perícia dela < 50 Regular; 50+ Difícil; 90+ Extremo.
- Níveis: Crítico (01) > Extremo > Sólido > Regular > Fracasso > **Desastre** (100; 96-100 se precisava de menos de 50).
- **Bônus/penalidade**: dezena extra; bônus fica a menor, penalidade a maior; máx. 2.
- **Teste forçado**: segunda e última tentativa, dizendo como; prenuncie o risco; falhou = consequência pior.
  Não se força: Fé, Sorte, combate, resistidos.
- **Sorte**: gastar para baixar um fracasso (não em Fé, Sorte, dano, forçado). Melhoria da Sorte no fim da sessão.
- **Ideia** (INT) quando o grupo empaca; **Saber** (EDU); **resistido**: maior nível ganha.

## Fé (p. 8)
- Começa = POD (máx. 99). `rolar.py fe FÉ PERDA --pod POD --hoje PERDIDO_HOJE --jogador "Nome" --motivo "..."`.
- Passou: perde o 1º valor; falhou: o 2º; desastre: o máximo. Sem bônus/penalidade, sem forçar.
- **5+ de uma vez → teste de POD** (o rolar.py faz): falhou = **abalo** 1D10 horas.
- **1/5 da Fé do começo do dia, somando o dia → crise de fé** (até ser restaurada).
- **Fé 0 → apostasia**: o personagem desiste e vira PNJ (conta como fim do personagem).
- Perdas de referência: zombaria 0/1 · perder emprego 0/1D3 · amigo desiste 1/1D4 · preso/ameaçado 0/1D4 ·
  traição na comunidade 1/1D6 · família contra 1/1D6 · falso milagre 0/1D4 · aparição de parente morto 1/1D6 ·
  **Grande Impostor 1D4/1D10+4** · mentir/negar a fé 1/1D6 (para salvar outra vida: 0/1) · ver irmão morto ou levado 1/1D8 ·
  fome e frio por dia 0/1D3 · pragas 0/1D4 · decreto de morte 1/1D6.
- **Discernimento antes** (diante de engano): sucesso = perda de fracasso pela metade; Extremo = só a de sucesso.
- **Recuperar**: Escrituras de um irmão +1D4 (1×/dia/pessoa) · livramento +1D6 · conexão-chave protegida +1D6 ·
  dia de descanso seguro +1D3 (encerra a crise) · fim de etapa +1D6 a +2D6 · perícia a 90+ +2D6.

## Criação (p. 4-6)
- FOR, CON, DES, APA, POD 3D6×5; TAM, INT, EDU (2D6+6)×5 (ou 460 pontos, ou 40/50/50/50/60/60/70/80).
- PV = (CON+TAM)/10 · Fé = POD · Sorte 3D6×5 · MOV 7/8/9 · DX e Corpo por FOR+TAM:
  2-64 −2/−2 · 65-84 −1/−1 · 85-124 0/0 · 125-164 +1D4/1 · 165-204 +1D6/2.
- Ocupação: pontos (EDU×4 ou EDU×2 + outra×2), perícias e faixa de **Recursos**. Interesses pessoais INT×2.
- Idade (p. 4): mais velho = mais EDU, menos FOR/CON/DES/APA/MOV.

## Conflito e ferimentos (p. 9)
- **Os fiéis não atacam para ferir.** Defendem-se (Esquivar, segurar, empurrar, proteger). Ferir de propósito: Fé 1/1D6; matar: 1D4/1D10.
- Ordem pela DES. Corpo a corpo resistido (Esquivar ou Lutar). Dano + DX; Extremo = máximo; lâmina empala.
- **Lesão Grave**: metade ou mais dos PV num golpe (CON para não desmaiar). 0 PV com Lesão = **morrendo** (CON por rodada).
- **Fuga**: três trechos vencidos antes de três perdidos; cada trecho perdido custa algo.
- **Prisão**: Psicologia/Persuasão resistidos; Fé 0/1D4 por pressão; confessar esconderijos 1/1D6.
- **Desenvolvimento**: perícias marcadas, `rolar.py melhoria VALOR` (+1D10 se passar do valor ou 96+).

## Fases (p. 3)
Sinais → Decreto do Dia Comum (Sacudidura, Alto Clamor) → Pequeno tempo de angústia (sem a Marca, sem comprar/vender; fuga)
→ Fim da graça (secreto) → Pragas → Decreto de morte → Livramento.
