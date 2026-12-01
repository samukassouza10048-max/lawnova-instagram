"""Relógio da fila: fica de plantão ~5h40 conferindo a cada minuto se há post aprovado no horário.

O agendamento (cron) do GitHub dispara só de 8 em 8 horas ou mais em repositórios gratuitos,
então este processo fica rodando e, ao terminar, o workflow chama a si mesmo de novo.
"""
import subprocess
import sys
import time

import comum

DURACAO = 5 * 3600 + 40 * 60   # o GitHub encerra jobs com 6h
INTERVALO = 60                  # confere a cada 1 min
ESPERA_ERRO = 15 * 60           # depois de um erro, espera 15 min antes de tentar de novo


def atualizar():
    comum.git("fetch", "-q", "origin", "main")
    comum.git("reset", "-q", "--hard", "origin/main")


def vencidos():
    return [p.name for p, d in comum.posts()
            if d.get("aprovado") and not d.get("falhou") and comum.quando(d) <= comum.agora()]


def main():
    inicio = time.time()
    proxima_tentativa = 0
    while time.time() - inicio < DURACAO:
        try:
            atualizar()
            v = vencidos()
            if v and time.time() >= proxima_tentativa:
                print(time.strftime("%H:%M:%S"), "publicando:", v, flush=True)
                subprocess.run([sys.executable, "scripts/publicar.py"], cwd=comum.RAIZ)
                atualizar()
                if vencidos():  # algo falhou: o publicar.py já registrou o erro na issue
                    proxima_tentativa = time.time() + ESPERA_ERRO
        except Exception as e:  # nunca derruba o plantão por um erro passageiro (rede, git)
            print("erro no ciclo:", e, flush=True)
        time.sleep(INTERVALO)
    print("Fim do plantão; o workflow vai reiniciar o relógio.")


if __name__ == "__main__":
    main()
