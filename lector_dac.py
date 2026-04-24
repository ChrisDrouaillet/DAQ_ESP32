import matplotlib.pyplot as plt

# 1. Preparando los datos
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 25, 30]

# 2. Creando el gráfico de líneas
plt.plot(x, y, color='blue', marker='o')

# 3. Agregando detalles
plt.title("Ventas por Mes")
plt.xlabel("Mes")
plt.ylabel("Ventas (en $)")

# 4. Mostrando el gráfico en pantalla
plt.show()