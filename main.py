
import threading
import time  # Atualmente não está sendo utilizado
from wsgiref.validate import check_iterator

from prompt_toolkit import PromptSession, layout
from prompt_toolkit import print_formatted_text
from prompt_toolkit.formatted_text import HTML
from prompt_toolkit.patch_stdout import patch_stdout
from prompt_toolkit.application import Application
from prompt_toolkit.layout import Layout
from prompt_toolkit.layout.containers import HSplit, Window
from prompt_toolkit.widgets import Frame, TextArea
from prompt_toolkit.layout.controls import FormattedTextControl

titulo = Window(
    height=3,
    content=FormattedTextControl(
        HTML("<b><style fg='ansigreen'>POMODORO TIMER</style></b>")
    ),
    align="CENTER"
)

contador = Window(
    height=5,
    content=FormattedTextControl(formatar_tempo),
    align="CENTER"
)

comandos = Window(
    height=3,
    content=FormattedTextControl("INICIAR | PAUSAR | RESET | SAIR"),
    align="CENTER"
)

layout = Layout(
    HSplit([
        Frame(titulo, title="POMODORO"),
        Frame(contador, title="TEMPO"),
        Frame(comandos, title="COMANDOS")
    ])
)

app = Application(
    layout=layout,
    full_screen=True
)

app.run()

# Configurações iniciais do temporizador
default_time = 25
elapsed_time = default_time
status = "parado"


# Eventos utilizados para controlar a thread
executando = threading.Event()  # Controla se o temporizador pode contar
encerrar = threading.Event()    # Sinaliza o encerramento da thread


# Exibe o título formatado e os comandos disponíveis
print_formatted_text(HTML("<b>POMODORO TIMER</b>"))
print("Comandos: iniciar | reset | pausar | sair")

# Cria uma sessão para receber os comandos do usuário
sessao = PromptSession()

def formatar_tempo():
    minutos, segundos = divmod(elapsed_time, 60)
    return f"{minutos:02d}:{segundos:02d}"

def temporizador():
    global elapsed_time
    global status

    # Mantém a thread ativa até receber uma solicitação de encerramento
    while not encerrar.is_set():

        # Aguarda até que o evento executando seja ativado
        executando.wait()

        # Aguarda 1 segundo; retorna True imediatamente se encerrar for ativado
        if encerrar.wait(1):
            break

        # Verifica se o temporizador continua autorizado a contar
        if executando.is_set():
            elapsed_time -= 1

        # Exibe o tempo restante
        print(f"Tempo restante: {elapsed_time}")

        # Verifica se a sessão chegou ao fim
        if elapsed_time == 0:
            print("\nPomodoro finalizado!")

            # Atualiza o estado e interrompe a contagem
            status = "parado"
            executando.clear()

            # Prepara o tempo para uma nova sessão
            elapsed_time = default_time


# Cria uma thread secundária para executar o temporizador
thread = threading.Thread(target=temporizador)

# Inicia a execução da thread
thread.start()


# Protege a entrada de comandos contra interferências de outras impressões
with patch_stdout():

    # Mantém o programa recebendo comandos até o usuário sair
    while True:

        # Aguarda o comando digitado pelo usuário
        do_it = sessao.prompt(
            "O que deseja fazer a seguir? "
        ).lower()

        # INICIAR: começa ou retoma o temporizador
        if do_it == "iniciar" and status in ["pausado", "parado"]:
            status = "executando"
            print(elapsed_time)
            executando.set()

        # RESET: restaura o tempo e interrompe a contagem
        elif do_it == "reset":
            elapsed_time = default_time
            status = "parado"
            executando.clear()

        # PAUSAR: interrompe temporariamente a contagem
        elif do_it == "pausar" and status == "executando":
            status = "pausado"
            executando.clear()

        # SAIR: solicita o encerramento da thread e do programa
        elif do_it == "sair":
            encerrar.set()

            # Libera a thread caso esteja aguardando executando.wait()
            executando.set()

            status = "encerrado"

            # Aguarda a thread terminar antes de continuar
            thread.join()
            break


# Exibe as informações finais do temporizador
print(f"Status: {status}")
print(f"Tempo restante: {elapsed_time}")
