import random

elements = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
pass_lenght = int(input("Ingrese la longitud de lacontraseña:"))

password = ""
for i in range (pass_lenght):
    password += random.choice(elements)

print("Esta es tu contraseña segura:", password)

