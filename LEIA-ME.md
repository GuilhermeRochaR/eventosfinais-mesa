# Mesa de Eventos Finais com o Claude Code

## Abrir a mesa

- **Iniciar.bat**: abre a interface (chat + ficha ao vivo) em `http://localhost:8772`.
- **Menu.bat** (na pasta RPG, um nível acima): abre o **menu principal**, com todas as mesas no mesmo endereço e no
  mesmo link público. Por ele você troca de jogo sem fechar nada, e pode convidar amigos para terem um perfil próprio.
- **Entrar no Claude.bat**: login na conta do Claude, uma vez só.
- **Testar.bat**: testa a mesa inteira numa cópia descartável, com um Narrador falso (não gasta o plano).

A atualização automática está desligada nesta mesa (não há repositório no GitHub para ela ainda: veja
`ferramentas/atualizacao.json`).

## Como jogar

1. Abra a mesa e clique em **Começar uma história nova**. Escolha **Campanha** ou **One-shot** (uma tarde).
2. Crie o personagem pelo botão **Personagem** (assistente passo a passo ou conversando com o Narrador), ou use a ficha de
   exemplo `personagens/marta-vieira.md`.
3. O Narrador faz a Sessão Zero: cidade, fase dos eventos finais, o que junta os personagens, tom e limites.
4. Escreva o que o personagem faz. As caixinhas 🍀 (gastar Sorte) e 💪 (forçar o teste) já dizem ao Narrador o que fazer se
   um teste falhar.
- **Botões de escolha**: quando o Narrador oferece opções (na Sessão Zero, por exemplo), elas viram botões; tocar é o
  mesmo que escrever aquilo e enviar. No fim de cada narração vêm também três sugestões de ação para o seu personagem;
  cada jogador pode desligá-las em **⚙ → Jogo → Sugerir 3 ações a cada vez**. Dá sempre para escrever a sua.
- **Fim da sessão**: depois do resumo, a mesa pergunta o que você achou e fecha sozinha em 5 minutos. O botão **Nada a
  declarar, encerrar** fecha na hora; enquanto alguém escreve ou fala no 🎤, a contagem fica pausada (até 10 minutos parado).

## As regras em uma página

Leia `regras/resumo.md`. O essencial:
- **Teste**: 1D100 igual ou menos que a perícia. Difícil = metade; Extremo = um quinto.
- **Fé**: começa = POD. Teste de Fé diante do que abala a confiança (perde menos se passar). 5+ de uma vez → teste de POD
  (falhou = abalo por horas). Um quinto da Fé num dia → crise de fé. Fé 0 → apostasia: o personagem desiste.
- **Recuperar Fé**: um irmão que consola com as Escrituras, um livramento, um dia de descanso em segurança.
- **Os fiéis não atacam para ferir**: defendem-se, fogem, escondem-se. Ferir de propósito custa Fé.

## Jogar em grupo pela internet

No botão **Jogar em grupo**, a mesa gera um link de convite (pelo túnel da Cloudflare). Pelo **menu principal**, o link é um
só para todas as mesas. Cada amigo entra pelo navegador, no PC ou no celular, sem instalar nada.

## O que tem aqui

| Arquivo | Para quê |
|---|---|
| `CLAUDE.md` | As instruções do Narrador |
| `regras/livro.txt` | As regras completas do jogo (texto original desta mesa) |
| `regras/resumo.md`, `indice-livro.md` | Resumo e mapa das regras |
| `regras/regras-da-casa.md` | Improvisos e decisões já tomadas |
| `personagens/` | As fichas (`ficha-modelo.md` é o modelo) |
| `campanha/` | A campanha atual (criada ao começar a primeira história) |
| `ferramentas/` | A interface, os dados (`rolar.py`), a trilha, a aba EVOLUÇÃO (`evolucao.js` e `evoluir.py`: árvore, catálogo e upar), a busca no que já foi jogado (`lembrar.py`) e o resto do motor |

O motor é o mesmo das outras mesas (`sincronizar_motor.py` na pasta RPG). O que é próprio de Eventos Finais fica em
`ferramentas/sistema.py`, `sistema.js`, `sistema.css`, `glossario.js`, `rolar.py`, `criar-ficha.html`,
`personagens/ficha-modelo.md`, `regras/`, `modelos/`, `CLAUDE.md` e `testes/sistema_teste.py`.
