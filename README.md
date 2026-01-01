# 🤖 AI-Powered Hybrid Test Automation Framework

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Behave](https://img.shields.io/badge/BDD-Behave-green)
![Selenium](https://img.shields.io/badge/Web-Selenium-43B02A?logo=selenium&logoColor=white)
![Appium](https://img.shields.io/badge/Mobile-Appium-662D91?logo=appium&logoColor=white)
![Docker](https://img.shields.io/badge/Infrastructure-Docker-2496ED?logo=docker&logoColor=white)
![Gemini AI](https://img.shields.io/badge/AI-Google%20Gemini-8E75B2?logo=google&logoColor=white)

## 📋 Resumen (Overview)

Este proyecto es un **Framework de Automatización de Pruebas** híbrido, diseñado para validar aplicaciones **Web** y **Móviles** de manera unificada. Utiliza el patrón de diseño **Page Object Model (POM)** y **Behavior Driven Development (BDD)** para garantizar la escalabilidad y mantenibilidad del código.

La joya de la corona de este framework es su **Análisis de Fallos impulsado por IA**. Cuando una prueba falla, el sistema captura automáticamente una pantalla de la interfaz (Web o App), la procesa y la envía junto con el log de error a **Google Gemini AI**. La IA devuelve un diagnóstico estructurado (Causa, Tipo y Solución) que se adjunta automáticamente al reporte final.

## ✨ Características Principales

- 🌐 **Ejecución Híbrida Unificada**: Soporte nativo para Selenium (Web) y Appium (Android) en un solo repositorio.
- 🧠 **Diagnóstico con IA**: Análisis inteligente de la causa raíz mediante visión artificial para reducir el tiempo de debug.
- 🐳 **Infraestructura con Docker**: Orquestación de Selenium Grid (Hub + Nodes) mediante Docker Compose para pruebas paralelas y escalables.
- 🔄 **Gestión Inteligente de Recursos**: Sistema de *Auto-Healing* que limpia automáticamente contenedores Docker y procesos de Appium al finalizar la ejecución, evitando conflictos de puertos y consumo de memoria.
- 📱 **Mobile Ready**: Configuración optimizada para dispositivos Android físicos, manejando reinicios de sesión y esperas dinámicas de actividades.
- 📊 **Reportes de Alto Nivel**: Integración con **BehaveX** para generar reportes HTML detallados con evidencia fotográfica e insights de IA.

## 🏗️ Arquitectura del Framework

```mermaid
graph TD
    A[Features (Gherkin)] --> B[Step Definitions]
    B --> C[Page Objects (POM)]
    C --> D[Driver Factory (environment.py)]
    D --> E{Plataforma}
    E -->|Web| F[Selenium Grid / Docker]
    E -->|Mobile| G[Appium Server]
    
    subgraph "Gestión de Fallos & IA"
    H[Fallo Detectado] --> I[Captura de Pantalla]
    I --> J[Google Gemini Vision API]
    J --> K[Análisis (Causa/Solución)]
    K --> L[Reporte HTML]
    end

    subgraph "Auto-Cleanup"
    M[Fin de Ejecución] --> N{Check Resources}
    N -->|Web| O[Docker Compose Down]
    N -->|Mobile| P[Kill Appium Process]
    end
```

## 💡 Decisiones Técnicas

- **Por qué Python?**: Por su simplicidad y robusto ecosistema para IA y automatización.
- **Por qué Behave?**: Facilita la colaboración entre QA, Devs y Product Owners mediante lenguaje natural (Gherkin).
- **Por qué Docker?**: Garantiza que las pruebas se ejecuten en un entorno idéntico (navegadores, versiones) independientemente de la máquina del desarrollador.
- **Por qué Gemini AI?**: A diferencia de modelos de solo texto, Gemini Vision puede "ver" la interfaz, identificando errores visuales (popups, elementos superpuestos) que los logs tradicionales no muestran.

## 🚀 Instalación y Configuración

### Requisitos Previos
- **Python 3.11+**
- **Docker & Docker Compose**
- **Poetry** (Gestión de dependencias)
- **Appium Server & Android SDK** (para pruebas móviles)

### Configuración del Entorno

1.  **Clonar el repositorio:**
    ```bash
    git clone https://github.com/tu-usuario/automated-test-with-ai.git
    cd automated-test-with-ai
    ```

2.  **Instalar dependencias con Poetry:**
    ```bash
    poetry install
    ```

3.  **Configurar variables secretas:**
    Crea un archivo `.env` en la raíz del proyecto:
    ```ini
    GEMINI_API_KEY=tu_api_key_aqui
    HEADLESS=false
    ```

## 🏃‍♂️ Guía de Ejecución

### 🌐 Pruebas Web (Selenium Grid)
El framework utiliza Docker para la infraestructura Web. Al finalizar, el entorno se limpia automáticamente.

```bash
# Levanta el Grid y ejecuta los tests
docker-compose up -d
poetry run behavex features/web -t web --output-folder=output_web -D execution_mode=remote
```

### 📱 Pruebas Móviles (Appium)
Asegúrate de tener el servidor de Appium activo y tu dispositivo conectado.

```bash
# Ejecuta los tests (Appium se cerrará automáticamente al terminar)
poetry run behavex features/mobile -t mobile --output-folder=output_mobile
```

## 🧠 Ejemplo de Análisis de IA

En caso de fallo, el reporte incluirá una sección como esta:

> **AI Analysis:**
>
> ► **CAUSE**: Se detectó un mensaje de error "User is locked out" en la pantalla de login.
>
> ► **TYPE**: Test Data Issue.
>
> ► **FIX**: Utilizar el usuario `standard_user` en lugar de `locked_out_user` en el archivo de datos.

## 📂 Estructura de Carpetas

```plaintext
.
├── features/               # Archivos de texto Gherkin (Tests)
│   ├── mobile/             # Scenarios para App Android
│   ├── web/                # Scenarios para Navegador Web
│   └── steps/              # Step Definitions (Código que ejecuta los pasos)
├── src/
│   ├── pages/              # Page Objects (Encapsulamiento de UI)
│   │   ├── mobile/
│   │   └── web/
│   └── utils/              # Utilidades (Cliente IA, Helpers)
├── environment.py          # Hooks (Setup, Teardown, Auto-Cleanup)
├── docker-compose.yml      # Orquestación de Selenium Grid
└── pyproject.toml          # Gestión de dependencias
```

---
*Desarrollado con ❤️ para el ecosistema QA Automation - 2026*
