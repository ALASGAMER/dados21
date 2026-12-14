# Dados al 21 - Proyecto integrador
# Autor: Abraham Isaac Marin Rodriguez
# Materia: Logica de Programacion - UIDE
#
# Juego: lanzas dados y tienes que acercarte a 21 sin pasarte.
# El computador juega despues y lanza hasta tener 17 o mas.

import random

OBJETIVO = 21     # numero al que hay que llegar
MINIMO_PC = 17    # el computador lanza mientras tenga menos de esto


# ================== FUNCIONES DEL JUEGO ==================

def lanzarDado():
    return random.randint(1, 6)


def sumar(dados):
    total = 0
    for d in dados:
        total = total + d
    return total


def riesgoDePasarse(puntos):
    # Cuenta cuantas caras del dado (1 a 6) te harian pasar de 21
    carasQuePierden = 0
    for cara in range(1, 7):
        if puntos + cara > OBJETIVO:
            carasQuePierden = carasQuePierden + 1
    return round(carasQuePierden * 100 / 6)


def turnoComputador():
    dadosPC = [lanzarDado(), lanzarDado()]
    while sumar(dadosPC) < MINIMO_PC:
        dadosPC.append(lanzarDado())
    return dadosPC


def quienGana(puntosJugador, puntosPC):
    if puntosJugador > OBJETIVO:
        return 'pierde'
    elif puntosPC > OBJETIVO:
        return 'gana'
    elif puntosJugador > puntosPC:
        return 'gana'
    elif puntosJugador < puntosPC:
        return 'pierde'
    else:
        return 'empate'


def pedirOpcion(pregunta, opciones):
    # Repite la pregunta hasta que el usuario escriba una opcion valida
    respuesta = input(pregunta).strip().upper()
    while respuesta not in opciones:
        print('Opcion no valida. Escribe una de estas:', opciones)
        respuesta = input(pregunta).strip().upper()
    return respuesta


# ================== UNA PARTIDA ==================

def jugarPartida():
    dados = [lanzarDado(), lanzarDado()]
    print('\nTus dados:', dados, '=', sumar(dados), 'puntos')

    decision = 'L'
    while decision == 'L' and sumar(dados) < OBJETIVO:
        print('Riesgo de pasarte si lanzas:', riesgoDePasarse(sumar(dados)), '%')
        decision = pedirOpcion('Lanzas otro dado (L) o te plantas (P)? ', ['L', 'P'])
        if decision == 'L':
            dados.append(lanzarDado())
            print('Tus dados:', dados, '=', sumar(dados), 'puntos')

    puntos = sumar(dados)
    if puntos == OBJETIVO:
        print('21 exacto! Te plantas automaticamente.')

    puntosPC = 0
    if puntos <= OBJETIVO:
        print('Ahora juega el computador...')
        dadosPC = turnoComputador()
        puntosPC = sumar(dadosPC)
        print('Dados del computador:', dadosPC, '=', puntosPC, 'puntos')

    resultado = quienGana(puntos, puntosPC)
    if resultado == 'gana':
        print('GANASTE!')
    elif resultado == 'pierde':
        if puntos > OBJETIVO:
            print('Te pasaste de 21. Gana el computador.')
        else:
            print('Perdiste. El computador quedo mas cerca de 21.')
    else:
        print('Empate.')

    return (puntos, puntosPC, resultado)   # tupla con los datos de la partida


# ================== PROGRAMA PRINCIPAL ==================

def mostrarInstrucciones():
    print('\nINSTRUCCIONES')
    print('- Empiezas con 2 dados. Tu puntaje es la suma.')
    print('- Escribe L para lanzar otro dado o P para plantarte.')
    print('- Si pasas de 21 pierdes.')
    print('- Despues juega el computador: lanza hasta tener 17 o mas.')
    print('- Gana quien quede mas cerca de 21.')


def mostrarHistorial(historial):
    print('\nHISTORIAL DE PARTIDAS')
    if len(historial) == 0:
        print('No jugaste ninguna partida.')
        return
    numero = 1
    ganadas = 0
    for partida in historial:
        print(numero, '. Tu:', partida[0], 'pts  vs  Computador:', partida[1], 'pts  ->', partida[2])
        if partida[2] == 'gana':
            ganadas = ganadas + 1
        numero = numero + 1
    porcentaje = round(ganadas * 100 / len(historial))
    print('Ganaste', ganadas, 'de', len(historial), 'partidas (', porcentaje, '%)')
    if len(historial) >= 3 and porcentaje < 50:
        print('Dato: en los juegos de azar, a la larga suele ganar la casa.')


def menu():
    marcador = {'gana': 0, 'pierde': 0, 'empate': 0}   # diccionario
    historial = []                                      # lista de tuplas
    opcion = ''
    while opcion != '3':
        print('\n===== DADOS AL 21 =====')
        print('1. Jugar')
        print('2. Ver instrucciones')
        print('3. Salir')
        opcion = pedirOpcion('Elige una opcion: ', ['1', '2', '3'])
        if opcion == '1':
            otra = 'S'
            while otra == 'S':
                partida = jugarPartida()
                historial.append(partida)
                resultado = partida[2]
                marcador[resultado] = marcador[resultado] + 1
                print('Marcador:', marcador)
                otra = pedirOpcion('Jugar otra vez? (S/N): ', ['S', 'N'])
        elif opcion == '2':
            mostrarInstrucciones()
    mostrarHistorial(historial)
    print('Gracias por jugar Dados al 21!')


# Esto hace que el juego arranque solo cuando abres este archivo
# (y no cuando pruebas.py lo usa para hacer las pruebas)
if __name__ == '__main__':
    menu()
