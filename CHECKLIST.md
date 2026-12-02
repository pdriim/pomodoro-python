# 🍅 Projeto Pomodoro em Python — Checklist de desenvolvimento (revisado em 02/12)

## Como vamos trabalhar (regras do processo)

- Uma coisa por vez.
- Prever o resultado antes de rodar; só depois rodar e comparar.
- Toda decisão técnica tem uma frase de justificativa, escrita por mim.
- Design no papel antes do código: estados, contrato e ordem de execução primeiro.
- Descrever sintomas com precisão (texto exato do erro, o que aparece na tela), sem "deu problema".

---

## Etapa 0 — Fazer o código rodar (ordem de execução e ambiente)

- [x] Corrigir o `NameError` do `formatar_tempo` (definir antes de usar).
- [x] Entender chamada bloqueante (`sleep`, `input`).
- [x] Resolver o `NoConsoleScreenBufferError` (rodando no terminal local).
- [ ] Anotar por escrito como o erro do console foi resolvido e por que o Run do PyCharm falhava.
- [ ] Rodar o `teste.py` (`a = mostrar()` vs `b = mostrar`) e comparar com a previsão.
- [ ] Decidir se `formatar_tempo` leva parênteses na linha 30, com justificativa.
- [ ] Explicar com minhas palavras: quem chama `formatar_tempo` e quando.
- [ ] Esclarecer a ordem real: `app.run()`, `print("depois do app.run")` e o `while True` (colar linhas com números).
- [ ] Limpar o código: import `wsgiref`, imports sem uso (`time`, `TextArea`), `layout` reatribuído, `print` solto no `iniciar`.

## Etapa 1 — Design no papel (antes de codar)

- [ ] Decidir a interface única: tela cheia (`Application`) escolhida; justificar e anotar o que se perde.
- [ ] Descobrir como um clique ou tecla vira ação na tela cheia (chutar primeiro, depois pesquisar).
- [ ] Decidir o destino de `PromptSession`, `print_formatted_text` e `patch_stdout` (ficam ou saem).
- [ ] Listar os estados (parado, executando, pausado, encerrado) e as transições permitidas.
- [ ] Definir quem é o dono de `elapsed_time` e quem pode alterá-lo.
- [ ] Definir o contrato entre temporizador e interface: o que a interface lê, o que o temporizador expõe.
- [ ] Definir a unidade de `default_time` (minutos ou segundos) e onde a conversão acontece.
- [ ] Desenhar no papel a ordem de execução do arquivo, de cima para baixo.

## Etapa 2 — Lógica do temporizador (sem interface)

- [x] Criar contagem regressiva.
- [x] Implementar thread secundária.
- [x] Implementar `threading.Event`.
- [x] Implementar iniciar, pausar, reset e encerramento.
- [x] Usar `encerrar.wait(1)` em vez de `sleep(1)` (justificar: por quê?).
- [ ] Corrigir a corrida entre `elapsed_time -= 1` e o `reset` (duas threads na mesma variável).
- [ ] Tirar o `print` de dentro da thread (a thread atualiza o dado; quem mostra é a interface).
- [ ] Corrigir o reset automático em 0 (o usuário nunca chega a ver 00:00).
- [ ] Garantir que a pausa interrompa corretamente a contagem.
- [ ] Garantir que uma nova sessão possa começar após a conclusão.
- [ ] Testar todos os estados do temporizador.

## Etapa 3 — Interface visual (prompt_toolkit)

- [x] Instalar `prompt_toolkit`.
- [x] Conhecer `print_formatted_text()`, `HTML` e `patch_stdout()`.
- [x] Criar as áreas com `Window`, `HSplit`, `Layout` e `Frame`.
- [x] Centralizar os conteúdos.
- [ ] Definir paleta de cores (`Style` com classes).
- [ ] Melhorar espaçamento e hierarquia visual.
- [ ] Destacar o contador.
- [ ] Criar indicador visual de progresso (começar com valor fixo, função isolada).
- [ ] Finalizar o design do terminal.

## Etapa 4 — Integração

- [ ] Conectar o contador a `elapsed_time` (passando a função, não o resultado dela).
- [ ] Formatar o tempo em MM:SS.
- [ ] Atualizar a interface automaticamente a cada segundo.
- [ ] Integrar os comandos (botões ou teclas) com a lógica do temporizador.
- [ ] Integrar a interface com a thread do temporizador.
- [ ] Eliminar conflitos entre entrada e saída do terminal.

## Etapa 5 — Funcionalidades Pomodoro

- [ ] Configurar tempo de foco.
- [ ] Configurar pausa curta.
- [ ] Configurar pausa longa.
- [ ] Contabilizar sessões concluídas.
- [ ] Alternar automaticamente entre foco e descanso.
- [ ] Permitir personalização dos tempos.

## Etapa 6 — Persistência e histórico

- [ ] Criar histórico de sessões.
- [ ] Registrar horário de início e término.
- [ ] Salvar informações em JSON.
- [ ] Recuperar histórico ao iniciar o programa.
- [ ] Criar estatísticas de produtividade.

## Etapa 7 — Testes e publicação

- [ ] Separar o projeto em módulos.
- [ ] Criar testes com pytest.
- [ ] Tratar entradas inválidas.
- [ ] Melhorar tratamento de exceções.
- [ ] Atualizar o README.md (hoje em inglês e sem instruções de uso).
- [ ] Documentar instalação e utilização.
- [ ] Preparar repositório GitHub.
- [ ] Publicar versão inicial.

---

## Observações para a próxima sessão

**Ponto de retomada:** Etapa 0. Ordem:
1. Rodar o `teste.py`, comparar com a previsão e decidir sobre os parênteses da linha 30.
2. Mostrar as linhas ao redor do `app.run()` e do `print("depois do app.run")`, com números de linha.
3. Explicar como o erro do console foi resolvido.
4. Responder o que se perde ao escolher tela cheia.

**Por que a ordem mudou:** a paleta de cores (antiga Etapa 1) vai para a Etapa 3. Pintar uma tela cuja ordem de execução e arquitetura ainda não estão decididas é resolver no nível errado. A lógica do temporizador (Etapa 2) também vem antes da interface, para poder ser testada sozinha.

**Documento de apoio:** "Pomodoro em Python: mapa de ajustes do main.py" (Blocos A a D).

**Biblioteca principal da interface:** `prompt_toolkit`. **Linguagem:** Python.

**Objetivo:** temporizador Pomodoro com interface de terminal organizada, lógica independente e histórico de produtividade.
