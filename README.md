# business-intelligence-ecommerce

# 🛒 E-Commerce Analytics: Segmentación de Clientes y Rentabilidad

Este proyecto implementa un pipeline analítico end-to-end para un E-Commerce. Su objetivo principal es transformar datos transaccionales brutos en métricas de negocio (KPIs) accionables, integrando bases de datos relacionales con datos financieros en tiempo real mediante el consumo de APIs.

## 🛠️ Stack Tecnológico
* **Base de Datos:** MySQL (Diseño relacional, DDL, DML, DQL)
* **Lenguaje Core:** Python
* **Extracción e Ingesta:** SQLAlchemy, PyMySQL, `requests` (Consumo de API REST/JSON)
* **Procesamiento de Datos:** Pandas, NumPy (Data Wrangling, Binning, Feature Engineering)
* **Visualización:** Seaborn, Matplotlib

## 📂 Arquitectura del Pipeline

El sistema está diseñado en tres fases clave para garantizar escalabilidad y precisión comercial:

### 1. Backend Relacional (MySQL)
* Diseño de una base de datos normalizada (`ecommerce_pro`) con entidades interconectadas: `clientes`, `categorias`, `productos` y `ventas`.
* Garantía de integridad referencial para el registro histórico del volumen de operaciones.

### 2. Ingesta Dinámica y Conversión a Moneda Dura (API)
* Desarrollo de un script en Python que automatiza la conexión a MySQL para la extracción de la sabana de datos.
* **Integración de API en tiempo real:** Consumo de un endpoint público (`dolarapi.com`) para obtener la cotización actualizada del dólar (USD). 
* Transformación automática de toda la facturación y los costos locales a moneda dura para un análisis financiero sin distorsión inflacionaria.

### 3. Business Intelligence y Segmentación (Pandas & Seaborn)
Aplicación de lógica de negocios para generar los siguientes insights:
* **Cálculo del Ticket Promedio y Margen Neto:** Determinación de la rentabilidad real cruzando precios de venta vs. costos operativos.
* **Segmentación de Clientes (Binning):** Clasificación automática de la cartera en categorías de valor (`VIP`, `Frecuentes`, `En Riesgo`) basada en su volumen de facturación.
* **Dashboards:** Renderizado de un panel visual doble con Seaborn para identificar rápidamente las categorías de productos más rentables y la distribución de la base de clientes.

## 🚀 Instrucciones de Ejecución

Para replicar este entorno en una máquina local:
1. **Desplegar la Base de Datos:** Ejecutar el script SQL de creación en MySQL Workbench para construir el esquema `ecommerce_pro`.
2. **Instalar Dependencias:** Ejecutar en terminal `pip install pandas matplotlib seaborn sqlalchemy pymysql requests`.
3. **Ejecutar el Pipeline:** Configurar las credenciales locales en `analitica_ecommerce.py` y correr el script para extraer los datos, consultar la API y generar los reportes visuales.

## 👨‍💻 Autor

**Gastón Szylak**
* Estudiante de Ingeniería en Sistemas | Data Analytics & BI Trainee
* [LinkedIn](www.linkedin.com/in/gaston-ezequiel-szylak)
* [GitHub](https://github.com/gastonszylak)
