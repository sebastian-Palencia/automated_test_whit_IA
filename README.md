# AI-Powered Hybrid Test Automation Framework

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Behave](https://img.shields.io/badge/BDD-Behave-green)
![Selenium](https://img.shields.io/badge/Web-Selenium-43B02A?logo=selenium&logoColor=white)
![Appium](https://img.shields.io/badge/Mobile-Appium-662D91?logo=appium&logoColor=white)
![Docker](https://img.shields.io/badge/Infrastructure-Docker-2496ED?logo=docker&logoColor=white)
![Gemini AI](https://img.shields.io/badge/AI-Google%20Gemini-8E75B2?logo=google&logoColor=white)

## Overview

This is a hybrid **Test Automation Framework** designed to validate both **Web** and **Mobile** applications within a single codebase. It implements the **Page Object Model (POM)** pattern for maintainability and **Behavior Driven Development (BDD)** to ensure clear communication between technical and non-technical team members.

A standout feature is the **AI-Driven Failure Analysis**. When a test fails, the framework captures a screenshot, sends it along with the error log to **Google Gemini AI**, and automatically attaches a structured diagnosis (Cause, Type, Fix) to the final report.

## Key Features

-   **Unified Hybrid Execution**: Runs Selenium (Web) and Appium (Android) tests from the same repository.
-   **🧠 AI Diagnostics**: Uses computer vision to analyze the root cause of failures, identifying UI issues that standard logs might miss.
-   **🐳 Docker Infrastructure**: Orchestrates a Selenium Grid (Hub + Nodes) using Docker Compose for consistent, isolated execution environments.
-   **🔄 Smart Resource Management**: Includes an auto-healing mechanism that automatically cleans up Docker containers and Appium sessions after execution, preventing resource leaks.
-   **📊 Advanced Reporting**: Generates detailed HTML reports via **BehaveX**, featuring embedded screenshots, logs, and AI insights.

## Architecture

```mermaid
graph TD
    A["Features (Gherkin)"] --> B["Step Definitions"]
    B --> C["Page Objects (POM)"]
    C --> D["Driver Factory (environment.py)"]
    D --> E{"Platform"}
    E -->|Web| F["Selenium Grid / Docker"]
    E -->|Mobile| G["Appium Server"]
```
```mermaid
graph TD
    subgraph "Failure Handling & AI"
    H["Test Failure"] --> I["Capture Screenshot"]
    I --> J["Google Gemini Vision API"]
    J --> K["Analysis (Cause/Fix)"]
    K --> L["HTML Report"]
    end
```

## Technical Decisions

-   **Python**: Chosen for its simplicity and powerful libraries for automation and AI integration.
-   **Behave**: Enables BDD, allowing tests to be written in natural language (Gherkin).
-   **Docker**: Ensures the test environment (browsers, drivers) is identical across all machines, eliminating "it works on my machine" issues.
-   **Gemini AI**: Unlike text-only models, Gemini Vision can "see" the UI, detecting visual errors (popups, overlays) that traditional logs often miss.

## Setup & Installation

### Prerequisites

-   **Python 3.11+**
-   **Docker & Docker Compose**
-   **Poetry** (Dependency Management)
-   **Appium Server & Android SDK** (for mobile testing)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/sebastian-Palencia/automated_test_whit_IA.git
    cd automated-test-with-ai
    ```

2.  **Install dependencies:**
    ```bash
    poetry install
    ```

3.  **Configure Environment:**
    Create a `.env` file in the root directory:
    ```ini
    GEMINI_API_KEY=your_api_key_here
    HEADLESS=false
    ```

## Execution Guide

### 🌐 Web Testing (Selenium Grid)
The framework uses Docker for the web infrastructure. The environment is automatically cleaned up after execution.

```bash
# Starts the Grid, runs tests, and cleans up
docker-compose up -d
poetry run behavex features/web -t web --output-folder=output_web -D execution_mode=remote
```

### 📱 Mobile Testing (Appium)
Ensure your Appium server is running and a device/emulator is connected.

```bash
# Runs tests (Appium process is auto-closed on finish)
poetry run behavex features/mobile -t mobile --output-folder=output_mobile
```

## Example Reports

You can view the example reports generated from previous executions in the following directories:

-   **Web Reports**: [`output_web/report.html`](output_web/report.html)
-   **Mobile Reports**: [`output_mobile/report.html`](output_mobile/report.html)

## 🧠 AI Analysis Example

If a test fails, the report will include an AI-generated diagnosis:

> **AI Analysis:**
>
> ► **CAUSE**: Error message "User is locked out" detected on the login screen.
>
> ► **TYPE**: Test Data Issue.
>
> ► **FIX**: Use `standard_user` instead of `locked_out_user` in the data file.

## Project Structure

```plaintext
.
├── features/               # Gherkin Feature Files (Tests)
│   ├── mobile/             # Android Scenarios
│   └── web/                # Web Scenarios
├── src/
│   ├── pages/              # Page Objects (UI Encapsulation)
│   │   ├── mobile/
│   │   └── web/
│   └── utils/              # Utilities (AI Client, Helpers)
├── steps/              # Step Definitions (Implementation)
├── environment.py          # Hooks (Setup, Teardown, Auto-Cleanup)
├── docker-compose.yml      # Selenium Grid Orchestration
└── pyproject.toml          # Dependency Management
```

---
*Developed by Sebastian Palencia - QA Automation Engineer - 2026*
