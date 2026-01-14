def validador_contraseña(password):
    min = len(password) >= 8
    num = any(i.isdigit() for i in password)
    may = any(i.isupper() for i in password)
    return min and num and may

print(f"¿La contraseña Mlopron829 es valida?: {validador_contraseña("Mlopron829")}")
print(f"¿La contraseña mlopron829 es valida?: {validador_contraseña("mlopron829")}")
print(f"¿La contraseña mlopron es valida?: {validador_contraseña("mlopron")}")
print(f"¿La contraseña mlopronn es valida?: {validador_contraseña("mlopronn")}")