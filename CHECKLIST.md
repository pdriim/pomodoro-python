# 🍅 Projeto Pomodoro em Python — Checklist de desenvolvimento

## Etapa 1 — Interface visual (prompt_toolkit)

- [x] Instalar `prompt_toolkit`.
- [x] Configurar o terminal do PyCharm.
- [x] Criar `PromptSession`.
- [x] Conhecer `print_formatted_text()` e `HTML`.
- [x] Conhecer `patch_stdout()`.
- [x] Criar as áreas com `Window`.
- [x] Organizar as áreas com `HSplit`.
- [x] Criar o `Layout`.
- [x] Criar os painéis com `Frame`.
- [x] Centralizar os conteúdos.
- [ ] Definir paleta de cores.
- [ ] Melhorar espaçamento e hierarquia visual.
- [ ] Destacar o contador.
- [ ] Criar indicador visual de progresso.
- [ ] Finalizar o design do terminal.

## Etapa 2 — Integração da interface

- [ ] Conectar o contador à variável `elapsed_time`.
- [ ] Formatar o tempo em MM.
- [ ] Implementar atualização dinâmica da interface.
- [ ] Integrar a interface com a thread do temporizador.
- [ ] Integrar os comandos à interface.
- [ ] Eliminar conflitos entre entrada e saída do terminal.

## Etapa 3 — Lógica do temporizador

- [x] Criar contagem regressiva.
- [x] Implementar thread secundária.
- [x] Implementar `threading.Event`.
- [x] Implementar iniciar.
- [x] Implementar pausar.
- [x] Implementar reset.
- [x] Implementar encerramento.
- [ ] Corrigir sincronização entre as threads.
- [ ] Corrigir possíveis conflitos durante o reset.
- [ ] Garantir que a pausa interrompa corretamente a contagem.
- [ ] Garantir que uma nova sessão possa começar após a conclusão.
- [ ] Testar todos os estados do temporizador.

## Etapa 4 — Funcionalidades Pomodoro

- [ ] Configurar tempo de foco.
- [ ] Configurar pausa curta.
- [ ] Configurar pausa longa.
- [ ] Contabilizar sessões concluídas.
- [ ] Alternar automaticamente entre foco e descanso.
- [ ] Permitir personalização dos tempos.

## Etapa 5 — Persistência e histórico

- [ ] Criar histórico de sessões.
- [ ] Registrar horário de início e término.
- [ ] Salvar informações em JSON.
- [ ] Recuperar histórico ao iniciar o programa.
- [ ] Criar estatísticas de produtividade.

## Etapa 6 — Testes e publicação

- [ ] Separar o projeto em módulos.
- [ ] Criar testes com pytest.
- [ ] Tratar entradas inválidas.
- [ ] Melhorar tratamento de exceções.
- [ ] Criar README.md.
- [ ] Documentar instalação e utilização.
- [ ] Preparar repositório GitHub.
- [ ] Publicar versão inicial.

---

## Observações para a próxima sessão

**Ponto de retomada:** Etapa 1 — definir cores, espaçamento e identidade visual.

**Biblioteca principal da interface:** `prompt_toolkit`.

**Linguagem:** Python.

**Objetivo:** desenvolver um temporizador Pomodoro com interface de terminal organizada, lógica de execução independente e histórico de produtividade.
