import os
import time

os.system("")

CORES = {
    "vermelho": "\033[31m",
    "rosa": "\033[95m",
    "amarelo": "\033[33m",
    "ciano": "\033[36m",
    "normal": "\033[0m",
}

# Cada linha é: (lista_de_trechos, pausa_apos_a_linha)
# Cada trecho é: (texto, cor, velocidade_opcional)
estrofe_1 = [
    ([("E a tua história, eu não sei", "normal", 0.045)], 0.9),
    ([("Mas me diga só o que for ", "normal", 0.045), ("bom", "amarelo", 0.05)], 1.25),
    (
        [
            ("Um amor tão ", "normal", 0.042),
            ("puro", "rosa", 0.05),
            (" que ainda nem sabe a força que tem", "normal", 0.042),
        ],
        1.1,
    ),
    ([("É teu e de mais ninguém", "ciano", 0.045)], 1.45),
    ([], 0.55),
]

refrao = [
    ([("Te adoro em ", "normal", 0.04), ("tudo, tudo, tudo", "rosa", 0.038)], 0.75),
    ([("Quero mais que ", "normal", 0.04), ("tudo, tudo, tudo", "vermelho", 0.038)], 0.85),
    (
        [
            ("Te amar sem limites, viver uma ", "normal", 0.042),
            ("grande história", "amarelo", 0.048),
            (" ♥", "vermelho", 0.05),
        ],
        1.2,
    ),
]

letra_ajustada = estrofe_1 + refrao + [([], 0.45)] + refrao


def digitar(texto, cor="normal", velocidade=0.042):
    codigo_cor = CORES.get(cor, CORES["normal"])
    print(codigo_cor, end="")
    for caractere in texto:
        print(caractere, end="", flush=True)
        time.sleep(velocidade)
    print(CORES["normal"], end="")


def exibir_letra(linhas):
    for trechos, pausa in linhas:
        for item in trechos:
            texto, cor = item[0], item[1]
            vel = item[2] if len(item) > 2 else 0.042
            digitar(texto, cor, velocidade=vel)
        print()
        time.sleep(pausa)


if __name__ == "__main__":
    exibir_letra(letra_ajustada)