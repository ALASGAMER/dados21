# Pruebas de Dados al 21
# Se ejecuta igual que el juego: python pruebas.py
from dados21 import lanzarDado, sumar, riesgoDePasarse, turnoComputador, quienGana

# 1. El dado siempre sale entre 1 y 6
for i in range(500):
    assert 1 <= lanzarDado() <= 6
print('Prueba 1 OK: el dado siempre sale entre 1 y 6')

# 2. La suma de los dados es correcta
assert sumar([6, 5, 4]) == 15
print('Prueba 2 OK: la suma es correcta')

# 3. El riesgo de pasarse se calcula bien
assert riesgoDePasarse(15) == 0
assert riesgoDePasarse(17) == 33
assert riesgoDePasarse(19) == 67
assert riesgoDePasarse(21) == 100
print('Prueba 3 OK: riesgo 15 -> 0%, 17 -> 33%, 19 -> 67%, 21 -> 100%')

# 4. El computador nunca se planta con menos de 17
for i in range(200):
    assert sumar(turnoComputador()) >= 17
print('Prueba 4 OK: el computador siempre llega a 17 o mas')

# 5. Si el jugador se pasa de 21, pierde
assert quienGana(23, 18) == 'pierde'
print('Prueba 5 OK: con 23 puntos pierdes')

# 6. Si el computador se pasa de 21, gana el jugador
assert quienGana(12, 22) == 'gana'
print('Prueba 6 OK: si el computador se pasa, ganas')

# 7. Gana quien esta mas cerca de 21
assert quienGana(20, 18) == 'gana'
assert quienGana(17, 19) == 'pierde'
print('Prueba 7 OK: gana el que esta mas cerca de 21')

# 8. Mismos puntos es empate
assert quienGana(18, 18) == 'empate'
print('Prueba 8 OK: mismos puntos es empate')

print('\nTodas las pruebas pasaron.')
