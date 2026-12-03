import random

print ('JUEGO DE PIEDRA, PAPEL O TIJERA')
print('Escriba la opcion elejida')
opciones = ['piedra', 'papel', 'tijera']

jugador = input('Elige piedra, papel o tijera: ')

# La computadora elige aleatoriamente
computadora = random.choice(opciones)
print('Elección de la computadora:', computadora)

if jugador == computadora:
    print('Empate')

elif (jugador == 'piedra' and computadora == 'tijera'):
    print ('Ganaste')
elif (jugador == 'tijera' and computadora == 'papel'):
    print ('Ganaste')
elif (jugador == 'papel' and computadora == 'piedra'):
    print ('Ganaste')    
    

else:
    print('Perdiste')

print('Fin del juego')