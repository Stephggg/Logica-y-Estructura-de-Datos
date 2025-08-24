lista = []

# Agregar los primeros 5 números impares
num_impar = 1
for i in range(5):
    lista.append(num_impar)
    num_impar += 2

# Insertar los primeros 4 números pares al principio
num_par = 0
for i in range(4):
    lista.insert(i, num_par)
    num_par += 2

# Imprimir por separado usando índices
print("Números pares:", lista[:4])     # Primeros 4 elementos
print("Números impares:", lista[4:])   # El resto