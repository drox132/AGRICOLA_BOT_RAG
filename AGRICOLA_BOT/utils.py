from datetime import datetime


def titulo(texto):

    print()

    print("=" * 60)

    print(texto)

    print("=" * 60)


def imprimir_respuesta(respuesta):

    print()

    print("RESPUESTA")

    print("-" * 60)

    print(respuesta)

    print()


def tiempo():

    return datetime.now().strftime("%H:%M:%S")