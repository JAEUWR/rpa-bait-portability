# Bait Portability & Data Sanitization

### Descripción
Sistema RPA centrado en la integridad de los datos y la automatización de procesos de portabilidad numérica para la red Bait. El núcleo del proyecto se enfoca en la normalización de entradas de datos provenientes de dispositivos móviles para asegurar su compatibilidad con los sistemas centrales de validación.

### Key Features
- **Sanitización de Datos Multicapa:** Limpieza avanzada de cadenas mediante normalización Unicode (NFKC/NFD), eliminando caracteres especiales, fuentes no estándar y acentos que podrían comprometer la validación.
- **Lógica de Validación de Negocio:** Implementación de reglas estrictas mediante expresiones regulares para garantizar el cumplimiento de formatos telefónicos de 10 dígitos y NIPs de 4 dígitos.
- **Manejo de UI Asíncrona:** Monitoreo constante de la visibilidad de elementos de carga (bait-loader) para coordinar las acciones del bot con la velocidad de respuesta del servidor.
- **Modularidad de Limpieza:** Clase DataSanitizer independiente que permite la reutilización de la lógica de limpieza en otros proyectos de la organización.

### Stack
- Python
- Selenium WebDriver
- Unicodedata / Regex
- Google Sheets API