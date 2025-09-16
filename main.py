# from machine import Pin
# from machine import mem32
# from machine import ADC 
# import time 
# from time import sleep, sleep_ms

# # Definir pines 
# #Pines para el semáforo 1 (80 hacia el éxito)
# LedRojoVehicular= Pin(0,Pin.OUT)
# LedAmarilloVehicular= Pin(2,Pin.OUT)
# LedVerdeVehicular= Pin(4,Pin.OUT)
# #Pines para el semáforo 2 (80 subiendo)
# LedRojoVehicular2= Pin(22,Pin.OUT)
# LedAmarilloVehicular2= Pin(21,Pin.OUT)
# LedVerdeVehicular2= Pin(18,Pin.OUT)
# #Pines para el semáforo peatonal 1 del giro de la 80 subiendo
# LedRojoPeatonal= Pin(19,Pin.OUT)
# LedVerdePeatonal= Pin(23,Pin.OUT)
# #Pines para el semáforo que atraviesa la 80 y baja hacia el éxito
# LedRojoVehicular3= Pin(5,Pin.OUT)
# LedAmarilloVehicular3= Pin(13,Pin.OUT)
# LedVerdeVehicular3= Pin(12,Pin.OUT)
# #Pines para el semáforo que gira y sube la 80
# LedRojoVehicular4= Pin(16,Pin.OUT)
# LedAmarilloVehicular4= Pin(17,Pin.OUT)
# LedVerdeVehicular4= Pin(25,Pin.OUT)
# #Pines para el semáforo peatonal 2 del semáforo que atraviesa la 80 y gira y sube la 80
# LedRojoPeatonal2=Pin(14,Pin.OUT)
# LedVerdePeatonal2=Pin(27,Pin.OUT)
# #Pines para el potenciometro


# bandera=0       

# def interrupcion(pin):
#     global bandera
#     print("Botón presionado")
#     bandera=1

# pulsador_interrupcion = Pin(15,Pin.IN)
# pulsador_interrupcion.irq(trigger=Pin.IRQ_RISING, handler=interrupcion)
# #La línea anterior es ejecutar la interrupción del botón del peaton en el flanco de subida

# GPIO_SET = const(0x3FF44008)
# GPIO_CLEAR = const(0x3FF4400C)
# #Registro de posición de memoria. 

# potenciometro= ADC(Pin(26))
# potenciometro.atten(ADC.ATTN_11DB) #Rango de 0 a 3.6V
# potenciometro.width(ADC.WIDTH_12BIT)

    
# while True:
#     valor_potenciometro= potenciometro.read()
#     print("Valor del potenciometro: ", valor_potenciometro)
# # Semaforo 1 y 4 en verde, peatonales 1 y 2, semaforo 2 y 3 en rojo. 
#     mem32[GPIO_SET] = 0B0010010010000100000000110000
#     sleep_ms(9000 + valor_potenciometro)# El valor del potenciometro agregar a los verdes y rojos. 
#     # Parpadeo del semaforo  80 Bajando y girando hacia la 75 en verde (o sea pines 4,19 en bajo y 21,23,34,13 en alto)
#     mem32[GPIO_CLEAR] = 0B0000000000000000000000010000
#     sleep_ms(500) 
#     mem32[GPIO_SET] = 0B0010010010000100000000110000
#     sleep_ms(500)
#     mem32[GPIO_CLEAR] = 0B0000000000000000000000010000
#     sleep_ms(500) 
#     mem32[GPIO_SET] = 0B0010010010000100000000110000
#     sleep_ms(500)
#     mem32[GPIO_CLEAR] = 0B0000000000000000000000010000
#     sleep_ms(500) 
#     mem32[GPIO_SET] = 0B0010010010000100000000110000
#     sleep_ms(500)
#     mem32[GPIO_CLEAR] = 0B0000000000000000000000010000
#     sleep_ms(500) 
#     mem32[GPIO_SET] = 0B0010010010000100000000110000
#     sleep_ms(500)
#     mem32[GPIO_CLEAR] = 0B0000000000000000000000010000
#     sleep_ms(500)
#     mem32[GPIO_SET] = 0B0010010010000100000000100100
#     sleep_ms(3000)
#     mem32[GPIO_CLEAR] = 0B0000000010000000000000100100
#     mem32[GPIO_SET] = 0B0010100000000101000000000001
#     sleep_ms(9000 + valor_potenciometro) # Aqui el semaforo 3 y el 4 estan en verde y el peatonal 1 en verde y el 2 en rojo. 
#     mem32[GPIO_CLEAR] = 0B0010100000000001000000000000
#     sleep_ms(500)
#     mem32[GPIO_SET] = 0B0010100000000101000000000001
#     sleep_ms(500)
#     mem32[GPIO_CLEAR] = 0B0010100000000001000000000000
#     sleep_ms(500)
#     mem32[GPIO_SET] = 0B0010100000000101000000000001
#     sleep_ms(500)
#     mem32[GPIO_CLEAR] = 0B0010100000000001000000000000
#     sleep_ms(500)
#     mem32[GPIO_SET] = 0B0010100000000101000000000001
#     sleep_ms(500)
#     mem32[GPIO_CLEAR] = 0B0010100000000001000000000000
#     sleep_ms(500)
#     mem32[GPIO_SET] = 0B0010100000000101000000000001
#     sleep_ms(500)
#     mem32[GPIO_CLEAR] = 0B0010100000000001000000000000
#     sleep_ms(500)
#     mem32[GPIO_SET] = 0B0000000010100010000000000000
#     sleep_ms(3000) # Amarillo semaforo 3, 4 y rojo del peatonal 1
#     mem32[GPIO_CLEAR] = 0B0000010000100110000000000000 #Apagar amarillo semaforo 3 y 4
#     mem32[GPIO_SET] = 0B1000000011010000000000100001
#     sleep_ms(9000 + valor_potenciometro) # Semaforo 2 en verde, peatonal 1 en rojo y peatonal 2 en verde. 
#     mem32[GPIO_CLEAR] = 0B1000000001000000000000000000
#     sleep_ms(500)
#     mem32[GPIO_SET] = 0B1000000011010000000000100001
#     sleep_ms(500)
#     mem32[GPIO_CLEAR] = 0B1000000001000000000000000000
#     sleep_ms(500)
#     mem32[GPIO_SET] = 0B1000000011010000000000100001
#     sleep_ms(500)
#     mem32[GPIO_CLEAR] = 0B1000000001000000000000000000
#     sleep_ms(500)
#     mem32[GPIO_SET] = 0B1000000011010000000000100001
#     sleep_ms(500)
#     mem32[GPIO_CLEAR] = 0B1000000001000000000000000000
#     sleep_ms(500)
#     mem32[GPIO_SET] = 0B1000000011010000000000100001
#     sleep_ms(500)
#     mem32[GPIO_CLEAR] = 0B1000000001000000000000000000
#     sleep_ms(500)
#     mem32[GPIO_SET] = 0B0000001010010100000000100001
#     sleep_ms(3000) # Amarillo semaforo 2 y rojo peatonal 1
#     mem32[GPIO_CLEAR] = 0B1000001000010000000000000001 #Apagar amarillo semaforo 2  
#     if bandera_peaton==1: # Si se presionó el botón del peatonal
#         mem32[GPIO_CLEAR] = 0B0010000011000101000000010000 # Apagar verdes semáforos 1,2,3,4 y apagar rojos peatonales. 
#         mem32[GPIO_SET] = 0B1000110000010000000000100001 # Encender rojos semáforos 1,2,3,4 y encender verdes peatonales. 
#         sleep_ms(7000) # Tiempo para que crucen los peatones
#         mem32[GPIO_CLEAR] = 0B1000100000000000000000000000 # Parpadeo del semaforo peatonal 1 en verde y el peatonal 2.
#         sleep_ms(500)
#         mem32[GPIO_SET] = 0B1000110000010000000000100001
#         sleep_ms(500)
#         mem32[GPIO_CLEAR] = 0B1000100000000000000000000000 # Parpadeo del semaforo peatonal 1 en verde y el peatonal 2.
#         sleep_ms(500)
#         mem32[GPIO_SET] = 0B1000110000010000000000100001
#         sleep_ms(500)
#         mem32[GPIO_CLEAR] = 0B1000100000000000000000000000 # Parpadeo del semaforo peatonal 1 en verde y el peatonal 2.
#         sleep_ms(500)
#         mem32[GPIO_SET] = 0B1000110000010000000000100001
#         sleep_ms(500)
#         mem32[GPIO_CLEAR] = 0B1000100000000000000000000000 # Parpadeo del semaforo peatonal 1 en verde y el peatonal 2.
#         sleep_ms(500)
#         mem32[GPIO_CLEAR] = 0B1000110000010000000000100001
#         bandera_peaton=0 # Reiniciar la bandera para que no vuelva a entrar a este if hasta que se presione el botón nuevamente.


# =============================
# Librerías
# =============================
from machine import Pin, TouchPad, ADC, mem32
from time import sleep, sleep_ms

# =============================
# Variables globales
# =============================
modo = 0  # 0 = Semáforo, 1 = Cardíaco
bandera_peaton = 0

# =============================
# Pines para modo cardíaco
# =============================
led = Pin(2, Pin.OUT)
buzzer = Pin(0, Pin.OUT)

touch = TouchPad(Pin(33))  # TouchPad para activar buzzer/led

# =============================
# Pines para semáforo
# =============================
LedRojoVehicular= Pin(0,Pin.OUT)
LedAmarilloVehicular= Pin(2,Pin.OUT)
LedVerdeVehicular= Pin(4,Pin.OUT)

LedRojoVehicular2= Pin(22,Pin.OUT)
LedAmarilloVehicular2= Pin(21,Pin.OUT)
LedVerdeVehicular2= Pin(18,Pin.OUT)

LedRojoPeatonal= Pin(19,Pin.OUT)
LedVerdePeatonal= Pin(23,Pin.OUT)

LedRojoVehicular3= Pin(5,Pin.OUT)
LedAmarilloVehicular3= Pin(13,Pin.OUT)
LedVerdeVehicular3= Pin(12,Pin.OUT)

LedRojoVehicular4= Pin(16,Pin.OUT)
LedAmarilloVehicular4= Pin(17,Pin.OUT)
LedVerdeVehicular4= Pin(25,Pin.OUT)

LedRojoPeatonal2=Pin(14,Pin.OUT)
LedVerdePeatonal2=Pin(27,Pin.OUT)

# Potenciómetro
potenciometro= ADC(Pin(26))
potenciometro.atten(ADC.ATTN_11DB)
potenciometro.width(ADC.WIDTH_12BIT)

GPIO_SET = const(0x3FF44008)
GPIO_CLEAR = const(0x3FF4400C)

# =============================
# Interrupciones
# =============================
def cambiar_modo(pin):
    """Cambia entre modo semáforo y modo cardíaco"""
    global modo
    modo = not modo
    print(">> Modo cambiado:", "Semáforo" if modo==0 else "Cardíaco")
    sleep(0.3)

def boton_peatonal(pin):
    """Activa bandera para dar paso peatonal"""
    global bandera_peaton
    bandera_peaton = 1
    print(">> Botón peatonal presionado")

# Pulsador para cambiar de modo
pulsador_modo = Pin(32, Pin.IN, Pin.PULL_DOWN)
pulsador_modo.irq(trigger=Pin.IRQ_RISING, handler=cambiar_modo)

# Pulsador para peatones
pulsador_interrupcion = Pin(15,Pin.IN)
pulsador_interrupcion.irq(trigger=Pin.IRQ_RISING, handler=boton_peatonal)

# =============================
# Función: MODO CARDÍACO
# =============================
def modo_cardiaco():
    valor = touch.read()
    if valor < 100:  # Umbral de toque
        buzzer.off()
        led.on()
    else:
        buzzer.on()
        led.off()
    sleep(0.1)

# =============================
# Función: MODO SEMÁFORO
# =============================
def modo_semaforo():
    global bandera_peaton
    valor_potenciometro = potenciometro.read()
    print("Valor del potenciometro: ", valor_potenciometro)
# Semaforo 1 y 4 en verde, peatonales 1 y 2, semaforo 2 y 3 en rojo. 
    mem32[GPIO_SET] = 0B0010010010000100000000110000
    sleep_ms(9000 + valor_potenciometro)# El valor del potenciometro agregar a los verdes y rojos. 
    # Parpadeo del semaforo  80 Bajando y girando hacia la 75 en verde (o sea pines 4,19 en bajo y 21,23,34,13 en alto)
    mem32[GPIO_CLEAR] = 0B0000000000000000000000010000
    sleep_ms(500) 
    mem32[GPIO_SET] = 0B0010010010000100000000110000
    sleep_ms(500)
    mem32[GPIO_CLEAR] = 0B0000000000000000000000010000
    sleep_ms(500) 
    mem32[GPIO_SET] = 0B0010010010000100000000110000
    sleep_ms(500)
    mem32[GPIO_CLEAR] = 0B0000000000000000000000010000
    sleep_ms(500) 
    mem32[GPIO_SET] = 0B0010010010000100000000110000
    sleep_ms(500)
    mem32[GPIO_CLEAR] = 0B0000000000000000000000010000
    sleep_ms(500) 
    mem32[GPIO_SET] = 0B0010010010000100000000110000
    sleep_ms(500)
    mem32[GPIO_CLEAR] = 0B0000000000000000000000010000
    sleep_ms(500)
    mem32[GPIO_SET] = 0B0010010010000100000000100100
    sleep_ms(3000)
    mem32[GPIO_CLEAR] = 0B0000000010000000000000100100
    mem32[GPIO_SET] = 0B0010100000000101000000000001
    sleep_ms(9000 + valor_potenciometro) # Aqui el semaforo 3 y el 4 estan en verde y el peatonal 1 en verde y el 2 en rojo. 
    mem32[GPIO_CLEAR] = 0B0010100000000001000000000000
    sleep_ms(500)
    mem32[GPIO_SET] = 0B0010100000000101000000000001
    sleep_ms(500)
    mem32[GPIO_CLEAR] = 0B0010100000000001000000000000
    sleep_ms(500)
    mem32[GPIO_SET] = 0B0010100000000101000000000001
    sleep_ms(500)
    mem32[GPIO_CLEAR] = 0B0010100000000001000000000000
    sleep_ms(500)
    mem32[GPIO_SET] = 0B0010100000000101000000000001
    sleep_ms(500)
    mem32[GPIO_CLEAR] = 0B0010100000000001000000000000
    sleep_ms(500)
    mem32[GPIO_SET] = 0B0010100000000101000000000001
    sleep_ms(500)
    mem32[GPIO_CLEAR] = 0B0010100000000001000000000000
    sleep_ms(500)
    mem32[GPIO_SET] = 0B0000000010100010000000000000
    sleep_ms(3000) # Amarillo semaforo 3, 4 y rojo del peatonal 1
    mem32[GPIO_CLEAR] = 0B0000010000100110000000000000 #Apagar amarillo semaforo 3 y 4
    mem32[GPIO_SET] = 0B1000000011010000000000100001
    sleep_ms(9000 + valor_potenciometro) # Semaforo 2 en verde, peatonal 1 en rojo y peatonal 2 en verde. 
    mem32[GPIO_CLEAR] = 0B1000000001000000000000000000
    sleep_ms(500)
    mem32[GPIO_SET] = 0B1000000011010000000000100001
    sleep_ms(500)
    mem32[GPIO_CLEAR] = 0B1000000001000000000000000000
    sleep_ms(500)
    mem32[GPIO_SET] = 0B1000000011010000000000100001
    sleep_ms(500)
    mem32[GPIO_CLEAR] = 0B1000000001000000000000000000
    sleep_ms(500)
    mem32[GPIO_SET] = 0B1000000011010000000000100001
    sleep_ms(500)
    mem32[GPIO_CLEAR] = 0B1000000001000000000000000000
    sleep_ms(500)
    mem32[GPIO_SET] = 0B1000000011010000000000100001
    sleep_ms(500)
    mem32[GPIO_CLEAR] = 0B1000000001000000000000000000
    sleep_ms(500)
    mem32[GPIO_SET] = 0B0000001010010100000000100001
    sleep_ms(3000) # Amarillo semaforo 2 y rojo peatonal 1
    mem32[GPIO_CLEAR] = 0B1000001000010000000000000001 #Apagar amarillo semaforo 2  

    if bandera_peaton == 1:
        mem32[GPIO_CLEAR] = 0B0010000011000101000000010000 # Apagar verdes semáforos 1,2,3,4 y apagar rojos peatonales. 
        mem32[GPIO_SET] = 0B1000110000010000000000100001 # Encender rojos semáforos 1,2,3,4 y encender verdes peatonales. 
        sleep_ms(7000) # Tiempo para que crucen los peatones
        mem32[GPIO_CLEAR] = 0B1000100000000000000000000000 # Parpadeo del semaforo peatonal 1 en verde y el peatonal 2.
        sleep_ms(500)
        mem32[GPIO_SET] = 0B1000110000010000000000100001
        sleep_ms(500)
        mem32[GPIO_CLEAR] = 0B1000100000000000000000000000 # Parpadeo del semaforo peatonal 1 en verde y el peatonal 2.
        sleep_ms(500)
        mem32[GPIO_SET] = 0B1000110000010000000000100001
        sleep_ms(500)
        mem32[GPIO_CLEAR] = 0B1000100000000000000000000000 # Parpadeo del semaforo peatonal 1 en verde y el peatonal 2.
        sleep_ms(500)
        mem32[GPIO_SET] = 0B1000110000010000000000100001
        sleep_ms(500)
        mem32[GPIO_CLEAR] = 0B1000100000000000000000000000 # Parpadeo del semaforo peatonal 1 en verde y el peatonal 2.
        sleep_ms(500)
        mem32[GPIO_CLEAR] = 0B1000110000010000000000100001
        bandera_peaton=0 # Reiniciar la bandera para que no vuelva a entrar a este if hasta que se presione el botón nuevamente.

# =============================
# Loop principal
# =============================
while True:
    if modo == 0:
        modo_semaforo()
    else:
        modo_cardiaco()