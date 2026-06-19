# project_name: owaspt-a02-encrypt
# Tiene que ser seguro incluso si accedo a BBDD
BBDD = {}

# UTILIZAR EL ALGORITMO DE ENCRIPTACION
def sign_in(user:str, password:str):
    # Añadir al usuario con su contraseña en la BBDD
    BBDD[user] = password


# UTILIZAR EL ALGORITMO DE ENCRIPTACION
def login(user:str, password:str):
    # Si el usuario existe y la contraseña es valida
    # print("Loged")
    # Si no
    # print("Error")
    pass

# 0. No usar IA
# 1. Numeros aleatorios
# 2. el valor encriptado resultante sea de al menos 24 caracteres, es decir, que el len() del str encriptado sea de al menos 24
def escribeloquequieras(password:str):
    pass



# print(PPS_2026("contraseña")):
sign_in("Juan", "contraseñasegura")
# login("Juan", "contraseñasegura")

