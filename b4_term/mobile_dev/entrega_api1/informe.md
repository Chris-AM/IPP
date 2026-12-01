---
trabajo: Individual
modulo: 1
asignatura: Programación Móvil
ra: "Comprender el ecosistema Android y configurar el ambiente de desarrollo (Android Studio, SDK y AVD) para crear y ejecutar un primer proyecto."
docente: Michael Belmar
fecha: 11/06/2026
estudiante: Christian Aránguiz
carrera: Técnico en Programación
salida: "Actividad práctica – Módulo 1 – Aránguiz_Christian.docx"
---

## Introducción

La empresa Teclab S.A. se encuentra en la búsqueda de un nuevo desarrollador Android y, como parte de su proceso de selección, solicita el desarrollo de una prueba técnica: una aplicación de clima que permita visualizar el pronóstico de la ciudad actual del usuario y de otras cinco ciudades seleccionables. El proyecto se construye de manera incremental a lo largo de cuatro entregas, una por cada módulo de la asignatura, y debe desarrollarse en lenguaje Java, utilizando Android Studio como entorno de desarrollo integrado y Open Weather Map como fuente de datos.

La presente actividad corresponde a la primera etapa del proyecto y se enmarca en los contenidos del Módulo 1, orientados a la comprensión del ecosistema Android y a la configuración del ambiente de desarrollo. El objetivo de esta entrega es establecer las bases técnicas del proyecto: crear la aplicación «Weather App», construir su pantalla principal con un mensaje de bienvenida y los accesos a las funcionalidades futuras, y asegurar que la totalidad de los textos se gestione de forma externalizada, siguiendo las buenas prácticas propias del desarrollo Android.

## Desarrollo

Como paso previo al desarrollo, se configuró el ambiente de trabajo requerido por la asignatura. La instalación de Android Studio se realizó mediante Homebrew, el gestor de paquetes para macOS, ejecutando el comando brew install --cask android-studio. El uso de un gestor de paquetes permite una instalación reproducible, centralizada y con un control de versiones más sencillo que la instalación manual. Android Studio incorpora el Android SDK, las herramientas de línea de comandos y el administrador de dispositivos virtuales (AVD Manager). A partir de este último se creó un emulador basado en un dispositivo Pixel 7 con la imagen de sistema de Android 15 (API 35), sobre el cual se ejecutó y verificó la aplicación.

A continuación, se creó el proyecto con el nombre «Weather App», utilizando la plantilla Empty Views Activity, el lenguaje Java y una versión mínima de Android correspondiente a la API 24 (Android 7.0), que garantiza compatibilidad con aproximadamente el 99 % de los dispositivos del mercado. La estructura generada por Android Studio organiza el código fuente en app/src/main/java y los recursos en app/src/main/res, además del archivo de manifiesto y los archivos de configuración de Gradle.

![Imagen 1: Muestra la estructura del proyecto «Weather App», donde se distinguen la carpeta de código fuente, la carpeta de recursos res (con el layout y el archivo strings.xml) y los archivos de configuración de Gradle.](img/imagen1.png)

En cumplimiento de las buenas prácticas de desarrollo Android, la totalidad de los textos de la aplicación se externalizó en el archivo de recursos res/values/strings.xml, evitando que las cadenas queden escritas directamente en el código o en los layouts; cada texto se referencia mediante una clave, lo que facilita su mantenimiento y una eventual internacionalización. La interfaz de la pantalla principal se definió en el archivo de layout res/layout/activity_main.xml, utilizando un contenedor LinearLayout de orientación vertical que organiza, de manera centrada, un TextView con el mensaje de bienvenida y dos botones —«Pronóstico actual» y «Listado de ciudades»—, cada uno obteniendo su texto desde strings.xml mediante la notación @string/. Finalmente, la aplicación se compiló y ejecutó sobre el emulador, verificando que la pantalla principal se despliega correctamente.

![Imagen 2: Vista integrada del desarrollo. A la izquierda, el archivo strings.xml con las cadenas definidas (bienvenida, boton_pronostico y boton_listado) y el layout activity_main.xml con el TextView y los dos botones que las referencian; a la derecha, la aplicación «Weather App» en ejecución sobre el emulador, mostrando el mensaje de bienvenida y ambos botones.](img/imagen2.png)

La lógica de la pantalla reside en la clase MainActivity, que extiende de AppCompatActivity y, en su método onCreate, vincula la actividad con su layout mediante setContentView(R.layout.activity_main).

![Imagen 3: Presenta la clase MainActivity, responsable de inicializar la actividad principal y cargar la interfaz definida en el layout.](img/imagen3.png)

## Conclusión

En esta primera Actividad Práctica Integradora se establecieron las bases técnicas del proyecto Weather App. Se configuró un ambiente de desarrollo Android completo y funcional —Android Studio, SDK y un emulador Pixel 7— y se creó la estructura inicial de la aplicación en lenguaje Java, con su pantalla principal y los accesos a las funcionalidades que se desarrollarán en los módulos siguientes.

La externalización de los textos en el archivo strings.xml no solo da cumplimiento a la consigna, sino que refleja una práctica recomendada en el desarrollo Android, al separar el contenido de la presentación y facilitar el mantenimiento del proyecto. Asimismo, los botones incorporados dejan preparada la navegación hacia las pantallas que se construirán en la siguiente etapa, en particular el listado de ciudades correspondiente al Módulo 2.

De esta forma, la actividad cumple con los objetivos planteados y deja una base sólida y ordenada sobre la cual continuar el desarrollo incremental de la aplicación.

## Bibliografía

- Google LLC. (2025). Android Studio: guía del usuario. Android Developers. https://developer.android.com/studio
- Google LLC. (2025). Crea tu primera app. Android Developers. https://developer.android.com/training/basics/firstapp
- Basterra, J., Bertea, A., Borello, C., Castillo, J. y Venturi, M. (2017). Android OS Documentation, Release 0.1.
- OpenWeather. (2025). Weather API documentation. https://openweathermap.org/api
- Homebrew. (2025). Homebrew — The Missing Package Manager for macOS (or Linux). https://brew.sh
