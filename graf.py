import matplotlib.pyplot as plt



# Exemplo: Evolução de Vendas
meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai']
vendas = [100, 120, 110, 140, 135]

plt.figure(figsize=(8, 4))
plt.plot(meses, vendas, marker='o', color='teal', linewidth=2)
plt.title('Tendência de Vendas no Primeiro Semestre')
plt.xlabel('Meses')
plt.ylabel('Faturamento (R$)')
plt.grid(True, linestyle='--')
plt.show()
