import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

# 1. Configuración de la conexión a MySQL
usuario = "root"
contraseña = "22307706GAS"
host = "localhost"
base_datos = "portafolio"

# Crear el motor de conexión
engine = create_engine(f'mysql+pymysql://{usuario}:{contraseña}@{host}/{base_datos}')

# 2. Consulta SQL (Data Wrangling: multiplicamos cantidad por precio)
query = """
SELECT 
    i.ticker AS Activo, 
    i.tipo_activo AS Categoria, 
    SUM(m.cantidad * m.precio_compra) AS Capital_Invertido_USD 
FROM movimientos m 
JOIN instrumentos i ON m.id_instrumento = i.id_instrumento
GROUP BY i.ticker, i.tipo_activo 
ORDER BY Capital_Invertido_USD DESC;
"""

print("⏳ Conectando a la base de datos 'portafolio'...")

try:
    # 3. Extraer los datos a un DataFrame de Pandas
    df_cartera = pd.read_sql(query, engine)
    
    print("\n💰 POSICIÓN VALORIZADA ACTUAL:")
    print(df_cartera)
    
    # 4. Renderizado del Gráfico de Dona
    plt.figure(figsize=(10, 6))
    
    # Lista de colores para el gráfico
    colores = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    
    plt.pie(
        df_cartera['Capital_Invertido_USD'], 
        labels=df_cartera['Activo'], 
        autopct='%1.1f%%', 
        startangle=140, 
        colors=colores, 
        wedgeprops={'edgecolor': 'white', 'linewidth': 2}
    )
    
    # Dibujar el círculo blanco en el centro para transformar el Pie Chart en un Donut Chart
    centro_blanco = plt.Circle((0, 0), 0.70, fc='white')
    fig = plt.gcf()
    fig.gca().add_artist(centro_blanco)
    
    # Título y ajustes finales
    plt.title("Distribución de Capital de Inversión (Diversificación)", fontsize=14, fontweight='bold')
    plt.tight_layout()
    
    print("\n📊 Renderizando reporte visual de la cartera...")
    plt.show()

except Exception as e:
    print(f"\n❌ Ocurrió un error al procesar los datos: {e}")


