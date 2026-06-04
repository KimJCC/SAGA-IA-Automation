# Sistema de Automatización de Gestión Académica e Inteligencia Artificial (SAGA-IA)

Este repositorio contiene la arquitectura backend, la persistencia relacional y las configuraciones de orquestación para **SAGA-IA**, un ecosistema diseñado para mitigar la carga administrativa docente y potenciar el autoaprendizaje estudiantil mediante Inteligencia Artificial Generativa.

---

## 🚀 Arquitectura del Sistema
El ecosistema opera bajo un modelo modular y desacoplado compuesto por tres macro-componentes integrados:
1. **Backend Centralizador:** Motor lógico basado en webhooks locales encargado de administrar peticiones, control académico y el cálculo automatizado de zonas ponderadas acumulativas.
2. **Ingestor de Documentos con IA:** Módulo backend que realiza la extracción sintáctica de archivos PDF técnicos y delega en el LLM **Google Gemini** la transformación de texto plano a reactivos estructurados (JSON).
3. **Canal Estudiantil (Telegram Bot API):** Chatbot asíncrono que responde a demandas de estudio mediante consultas relacionales aleatorias (`ORDER BY RANDOM() LIMIT 1`) para entregar tarjetas de repaso con teclados interactivos (*Inline Keyboards*).

---

## 🛠️ Stack Tecnológico
* **Lenguaje Core Backend:** Java (Lógica de negocio, persistencia y control transaccional).
* **Scripting de Integración:** JavaScript ES6 (Manipulación avanzada de JSON y mapeo HTTP).
* **Orquestador de Microservicios:** n8n (Desplegado localmente en contenedores virtualizados).
* **Motores de Bases de Datos:** PostgreSQL / Microsoft SQL Server (Triggers y optimización de queries).
* **Modelo Cognitivo (IA):** Google Gemini Chat Model API.
* **Capa de Presentación:** HTML5 / CSS3 Nativo (Frontend administrativo en modo oscuro con simetría responsiva).

---

## 🧠 Curva de Aprendizaje y Desafíos Resueltos
Este proyecto representó una adopción tecnológica crucial, al ser la primera experiencia práctica implementando la herramienta de automatización de flujos **n8n** y gestionando la virtualización de infraestructura aislada mediante contenedores de **Docker Desktop**. 

Durante el ciclo de desarrollo se diagnosticaron y solucionaron con criterios de ingeniería las siguientes incidencias:
* **Manejo de Concurrencia (Error 409):** Mitigación del solapamiento de hilos síncronos en las consultas concurrentes sobre el token de Telegram.
* **Corrupción de Formatos en Oficina (Excel Bug):** Inyección de la directiva CSS de oficina `mso-number-format:"@"` para forzar la lectura estricta de notas fraccionadas como texto plano, evitando transformaciones automáticas a fechas.
* **Purificación de Cadenas URL (Errores 404/401):** Corrección y sanitización de caracteres ocultos en los headers de peticiones HTTP en la comunicación con APIs externas.

---

## 📊 Alcance Real y Límites del Proyecto
* **Fase de Emisión (100% Completada):** Despliegue funcional de entrega de cuestionarios enriquecidos en Markdown basados en la base de datos relacional de la IA.
* **Fase de Retorno (Suspendida):** Limitación de infraestructura en red local por el método de *Sondeo Continuo (Polling)*, el cual limpia buffers dinámicos cada 2 segundos e impide la captura estable del callback del botón en n8n. Queda planteada la migración futura a Webhooks HTTPS mediante un servidor en la nube (AWS/VPS).

---

## 📁 Estructura del Repositorio
* `script_material_estudio.sql`: Script DDL/DML extraído del contenedor Docker con el esquema e inserts de la IA.
* `workflows/`: Exportaciones de los flujos de automatización en formato JSON listos para ser importados en n8n.
* `docs/`: Documentación técnica avanzada e informe del sistema.
