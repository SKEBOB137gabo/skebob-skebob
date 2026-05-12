import random

vidas = 3
nivel = 1

print("😾 Bienvenido a el grupo de los bros antiguo🐓")
nombre = input("¿Cuál es tu nombre? ")
print("👋 Hola", nombre, "tienes", vidas, "💖vidas.💘 Ok veamos si sobrevives a el grupo 🗡️")

while vidas > 0:
    print("Estás en el nivel🗡️", nivel)
    
    # Nivel 1
    if nivel == 1:
        decision = input("🤔¿Quieres Salir del escondite?⁉️ (sí/no): ").lower()
        if decision == "si" or decision == "sí":
            print("Sales del escondite no hay nadie buscas otro lugar🔎🏃‍💨")
            nivel += 1
        else:
            print("🐓🗡️decides no irte Un pollo te encuentra y te elimina con su avion🛩️")
            vidas -= 1
            print("💔🗡️perdiste una vida te quedan", vidas, "❤️vidas... intenta no ser tan noob")

    # Nivel 2
    elif nivel == 2:
        camino = input("Hay dos caminos: Escuadron xd o los bros: 🔎🤔 ").lower()
        if camino == "escuadron xd":
            print("El 😺🗡️gato corrompido recibe el mensaje... va y te come💀☠️")
            vidas -= 1
            print("💔💀🗡️perdiste una vida te quedan", vidas, "💖vidas.")
        elif camino == "los bros":
            print("encuentras a luffy🍖 y mini pekka🥞 te protejen 🛡️")
            nivel += 1

    # Nivel 3
    elif nivel == 3:
        print("Te encuentras a un partido politico del PAN🥞🍞 Super fuerte que te ataca 👊🏼")
        accion = input("¿Quieres luchar o huir? ").lower()
        if accion == "luchar":
            resultado = random.randint(1, 2)
            if resultado == 1:
                print("😆ganaste la batalla agarraste 🔪un machete y lo partiste en 2")
                nivel += 1
            else:
                print("perdiste la batalla🛡️🗡️ el pan te elimino y te macheteo y te hico carnitas☠️💀")
                vidas -= 1
        elif accion == "huir":
            print("huyes🏃🏼 de el pan🍞le da un arrebato de ira y te atraviesa  ")
            vidas -= 1
            print("perdiste una vida te quedan💔", vidas, "vidas.")

    # Nivel 4
    elif nivel == 4:
        print("Guerra contra el grupo entero ")
        vida_jefe = 3
        
        while vida_jefe > 0 and vidas > 0:
            input("Presiona Enter para atacar al grupo 👊🏼🔪: ")
            dado_player = random.randint(1, 6)
            dado_jefe = random.randint(1, 6)
            print("Tu dado:🎲", dado_player)
            print("Dado del Grupo🎲:", dado_jefe)
            
            if dado_player > dado_jefe:
                print("¡Le haz pegado un machetazo🔪 al grupo  te quieren eliminar!")
                vida_jefe -= 1
            elif dado_player < dado_jefe:
                print("el grupo te ha puesto a pelear con tango🐕... pierdes una vida")
                vidas -= 1
            else:
                print("Empate, vuelve a tirar los dados🎲")
        
        if vida_jefe <= 0:
            print("🥳¡Felicidades, lograste ganar el juego!😆   pero te  das cuanta que estas infectado por una mordida del pan")
            break

# Fuera del while
if vidas <= 0:
    print("Te has quedado sin vidas💔💀 luffy y pekka se van  decepcionados de lo que no lograste")

jugar_otra_vez = input("¿Quieres jugar otra vez? (sí/no): ").lower()
if jugar_otra_vez == "si" or jugar_otra_vez == "sí":
    print("ok hay vamos de nuevo😆")