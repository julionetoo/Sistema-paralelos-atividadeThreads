import threading
import random
import time

DISTANCIA = 50  # metros da corrida
vencedor = None
lock = threading.Lock()


class Sapo(threading.Thread):
    def __init__(self, nome):
        super().__init__()
        self.nome = nome
        self.posicao = 0

    def run(self):
        global vencedor

        while self.posicao < DISTANCIA:
            salto = random.randint(1, 5)  # avanço entre 1 e 5 metros
            self.posicao += salto

            if self.posicao > DISTANCIA:
                self.posicao = DISTANCIA

            print(f"{self.nome} pulou {salto}m → posição: {self.posicao}m")

            time.sleep(random.uniform(0.1, 0.5))  # tempo aleatório

        # Verifica vencedor (região crítica)
        with lock:
            if vencedor is None:
                vencedor = self.nome
                print(f"\n🏆 {self.nome} VENCEU A CORRIDA!\n")


def main():
    sapos = [
        Sapo("Sapo 1"),
        Sapo("Sapo 2"),
        Sapo("Sapo 3"),
        Sapo("Sapo 4"),
        Sapo("Sapo 5")
    ]

    # Inicia as threads
    for sapo in sapos:
        sapo.start()

    # Aguarda todas terminarem
    for sapo in sapos:
        sapo.join()

    print("Corrida finalizada!")


if __name__ == "__main__":
    main()