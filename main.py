# project_name: owaspt-a02-encrypt
# Tiene que ser seguro incluso si accedo a BBDD
BBDD = {}
ENCRYPTION_KEY = "ñlajhsd12738912b3kzxqpi"

# UTILIZAR EL ALGORITMO DE ENCRIPTACION
def sign_in(user:str, password:str):
    # Añadir al usuario con su contraseña en la BBDD
    BBDD[user] = BAC112(password, ENCRYPTION_KEY)


# UTILIZAR EL ALGORITMO DE ENCRIPTACION
def login(user:str, password:str):
    if user in BBDD and BAC112(password, ENCRYPTION_KEY) == BBDD[user]:
        print("Logged")
    else:
        print("Error")

def es_par_pos_abcdario(caracter:str) -> bool:
    abcdario = "abcdefghijklmnopqrstuvwxyz"
    posicion = 0
    for letra in abcdario:
        if letra == caracter.lower():
            if posicion % 2 == 0:
                return True
            else:
                return False
        posicion += 1
    return False  


def BAC112(password:str, encryption_key:str):
    abcdario = "abcdefghijklmnopqrstuvwxyz"
    num_and_symbols = "1!2@3#4~5%6&7/89)"
    num_and_symbols_pos = 1
    new_password = ""
    encryption_key_pos = 1

    for letra in password:
        if es_par_pos_abcdario(letra) == True:
            new_password += encryption_key[encryption_key_pos]
            new_password += letra
            encryption_key_pos += 2
            if encryption_key_pos > len(encryption_key) - 1:
                encryption_key_pos = 1
        else:
            new_password += num_and_symbols[num_and_symbols_pos]
            num_and_symbols_pos += 1
            if num_and_symbols_pos > len(num_and_symbols) - 1:
                num_and_symbols_pos = 1

    return new_password

def example_hash_function(password:str, encryption_key:str):
    # 1. Paso uno dividir el valor en dos partes
    # 2. A la parte uno concatenar cada caracter con la segunda mitad de ENCRYPTION_KEY
    # 3. La segunda parte ponerla en minuscula, cambiar todas las vocales por el 3 numero de la ENCRYPTION_KEY
    # ....
    new_hash = ""
    # 
    half_password_len = int(len(password)/2)
    first_part_password = password[:half_password_len]
    second_part_password = password[half_password_len:]

    # Split encryopted_key by number 8
    first_part_encryoted_key = encryption_key.split("8")[0]
    second_part_encrypted_key = encryption_key.split("8")[1]

    # Algorithym first part
    # Get the longest part between first_part_password and second_part_encrypted_key
    if first_part_password < second_part_encrypted_key:
        shortest = first_part_password
        longest = second_part_encrypted_key
    else:
        shortest = second_part_encrypted_key
        longest = first_part_encryoted_key

    position = 0
    for word in shortest:
        new_hash += word
        new_hash += longest[position]

    # Algorithym second part
    new_hash += second_part_password.replace("a", "e").replace("i", "u").replace("p", "k").upper()
    
    return new_hash

# # print(PPS_2026("contraseña")):
# sign_in("Juan", "contraseñasegura")
# # login("Juan", "contraseñasegura")
# print(BBDD)
# new_hash = example_hash_function("contraseña", ENCRYPTION_KEY)
# print(new_hash)
# print(BAC112("beduino*çñ;.", ENCRYPTION_KEY))
sign_in("Juan", "beduino*çñ;.")
sign_in("Migue", "elhueso")
sign_in("Diego", "diablomanito")
login("Diego", "queso")
login("Antonio", "elhueso")