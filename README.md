# 🧠 Análisis de Mortalidad en Colombia 2019

Aplicación web interactiva desarrollada en **Python** con **Streamlit** y **Plotly**, que permite explorar los datos de mortalidad en Colombia durante el año 2019.  
El proyecto transforma datos complejos en visualizaciones dinámicas para identificar patrones, tendencias y diferencias demográficas.

---

## 🎯 Objetivo

Analizar los datos de mortalidad en Colombia (2019) para identificar:
- Distribución de muertes por departamento.
- Variaciones mensuales en la mortalidad.
- Ciudades con mayor número de homicidios.
- Municipios con menor mortalidad.
- Principales causas de muerte.
- Diferencias de mortalidad por sexo.
- Distribución de muertes según grupos etarios.

---

## 🏗️ Estructura del proyecto

mortalidad_app/
│
├── app.py # Archivo principal de la aplicación
├── requirements.txt # Librerías necesarias
├── README.md # Descripción del proyecto
└── data/
├── Anexo1.NoFetal2019_CE_15-03-23.xlsx
├── Anexo2.CodigosDeMuerte_CE_15-03-23.xlsx
├── Divipola_CE_.xlsx
└── colombia_departamentos.json


- **app.py** → Contiene la lógica, carga de datos y generación de gráficos.  
- **data/** → Carpeta que almacena las bases de datos en formato Excel y el archivo GeoJSON.  
- **requirements.txt** → Archivo que garantiza la instalación de todas las dependencias.  
- **README.md** → Documento de descripción, guía de uso y despliegue.

---

## ⚙️ Requisitos

- Python 3.10 o superior  
- Librerías principales:
  - streamlit
  - plotly
  - pandas
  - openpyxl
  - numpy

Instálalas con:

```bash
pip install -r requirements.txt

✅ Despliegue:
Crear un repositorio en GitHub con todos los archivos del proyecto.
Iniciar sesión en Render.com
.Crear un nuevo servicio web (New Web Service).
Conectar el repositorio de GitHub con Render.
En la configuración:
Runtime: Python
Start Command:
streamlit run app.py --server.port 8501 --server.address 192.168.10.19:8501
Guardar y desplegar.

Una vez completado, Render generará un enlace público del tipo:
https://nombreproyecto.onrender.com

🧰 Software utilizado:
Python 3.11	Lenguaje de programación principal
Streamlit	Framework para crear aplicaciones web interactivas
Plotly	    Librería para visualizaciones dinámicas
Pandas	    Manipulación y análisis de datos
OpenPyXL	Lectura de archivos Excel (.xlsx)
VS Code     Entornos de desarrollo y generación de código
Render	    Plataforma de despliegue en la nube

💻 Instalación local

Para ejecutar la aplicación en tu computador:

Clonar el repositorio:
git clone https://github.com/usuario/mortalidad_app.git
Entrar en la carpeta del proyecto:
cd mortalidad_app
Instalar las dependencias:
pip install -r requirements.txt
Ejecutar la aplicación:
streamlit run app.py
Abrir el navegador en http://localhost:8501

📊 Visualizaciones y explicaciones de los resultados:

visualizaciones generadas por la aplicación:


### 1. 
![Muertes por departamentos](assets/01 disribución muertes por departamento.png)
**Descripción:** Este gráfico muestra as muertes por deprtamentos.

### 2. 
![Muertes por mes](assets/02 total muertes por mes.png)
**Descripción:** Muertes definidas por cada mes.

### 3. 
![Ciudades más violentas](assets/03 cinco ciudades mas violentas.png)
**Descripción:** Muestra llas cinco ciudades más violentas de cOlombia en 2019.

### 4. 
![Menor mortaldiad](assets/04 10 ciudades con menor mortalidad.png)
**Descripción:** Muestra las 10 ciudades menos vioenas de Colobmia en 2019.

### 5. 
![Causa de muerte](assets/05 10 principales causas de muerte.png)
**Descripción:** Muestra las 10 principales causas de muerte violenta en Colombia 2019.

### 6. 
![Muerte por sexo y departamento](assets/06 muerte por sexo y departamentos.png)
**Descripción:** Muestra la distribución por sexo y departamento. 

### 7. 
![muerte por grupo etáreo](assets/07 muerte por grupo etareo.png)
**Descripción:** Muestra la distrbución de muertes por rupos etáreos.
