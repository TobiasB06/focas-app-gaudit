# Seal Wikipedia - Aplicación Móvil

Una aplicación para explorar información sobre diferentes especies de focas del mundo. Desarrollada con Flet y Python.

## Características

- Interfaz optimizada para dispositivos móviles
- Búsqueda inteligente de focas por nombre o tipo científico
- Galería visual con tarjetas de información
- Vista detallada con información completa de cada especie
- Mapa de distribución geográfica
- Formulario para agregar nuevas especies

## Tecnología

- Frontend: Flet (Framework UI multiplataforma)
- Backend: Python 3
- Base de Datos: SQLite
- Tema: Modo oscuro

## Requisitos

```
flet
```

## Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/TobiasB06/focas-app-gaudit.git
cd focas-app-gaudit
```

2. Instalar dependencias:
```bash
pip install flet
```

3. Ejecutar la aplicación:
```bash
python main.py
```

## Estructura del Proyecto

```
focas-app-gaudit/
├── main.py           # Aplicación principal
├── database.py       # Lógica de base de datos
├── models.py         # Modelo de datos
├── requirements.txt  # Dependencias
├── seals.db         # Base de datos SQLite
└── README.md        # Este archivo
```

## Funcionalidades

- Vista principal con búsqueda en tiempo real
- Grid de tarjetas con imagen y información básica
- Vista detallada con datos completos
- Agregar nuevas especies mediante formulario
- Mapa de distribución por especie

