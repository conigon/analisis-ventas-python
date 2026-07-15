import pandas as pd
import matplotlib.pyplot as plt

# 1. Leer el archivo
df = pd.read_csv('ventas.csv')
print("=== TABLA DE VENTAS ===")
print(df)

# 2. Análisis básico
total = df['Ventas'].sum()
promedio = df['Ventas'].mean()
mes_max = df.loc[df['Ventas'].idxmax()]
producto_top = df.groupby('Producto')['Ventas'].sum().idxmax()

print(f"\n=== RESUMEN ===")
print(f"Total vendido: ${total}")
print(f"Promedio mensual: ${promedio:.2f}")
print(f"Mejor mes: {mes_max['Mes']} con ${mes_max['Ventas']}")
print(f"Producto estrella: {producto_top}")

# 3. Gráfico de barras
plt.figure(figsize=(8,5))
plt.bar(df['Mes'], df['Ventas'], color='skyblue')
plt.title('Ventas por Mes')
plt.xlabel('Mes')
plt.ylabel('Ventas $')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.savefig('grafico_ventas.png') # Guardamos la imagen
plt.show()