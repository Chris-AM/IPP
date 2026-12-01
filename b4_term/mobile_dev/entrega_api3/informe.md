---
trabajo: Individual
modulo: 3
asignatura: Programación Móvil
ra: "Aplicar mecanismos de almacenamiento local, consumo de API REST y procesamiento en segundo plano en Android para resolver requerimientos avanzados de una aplicación móvil."
docente: Michael Belmar
fecha: 06/07/2026
estudiante: Christian Aránguiz
carrera: Técnico en Programación
salida: "Actividad práctica – Módulo 3 – Aránguiz_Christian.docx"
---

## Introducción

En las actividades anteriores la aplicación quedó con sus aspectos básicos de uso resueltos: pantallas construidas sobre layouts propios, navegación entre actividades mediante intents y listados personalizados apoyados en un adaptador. La presente actividad avanza sobre esa base hacia las herramientas de uso avanzado del Módulo 3: el almacenamiento local de datos, el consumo de API REST y el procesamiento en segundo plano.

El caso de estudio es la empresa «E-commerce para todos C.A.», dedicada a la comercialización de productos del hogar, con sedes en Colombia y Chile y presencia reciente en México. La empresa plantea tres requerimientos: que sus clientes generen presupuestos personalizados con atención de un operador comercial cuando lo requieran, que la aplicación recuerde siempre las últimas cinco categorías visitadas para el estudio del departamento de Marketing, y que el envío de esa información ocurra sin interactuar con la persona, sin bloquear el uso de la aplicación y en formato JSON.

A lo largo del informe se argumenta cómo responder a cada requerimiento seleccionando, entre los mecanismos vistos en el módulo, el que mejor se ajusta a la naturaleza de cada dato y de cada proceso.

## Consigna 1: presupuestos personalizados y atención de un operador comercial

El requerimiento combina dos necesidades de distinta naturaleza: una de cálculo (generar el presupuesto) y una de comunicación (la atención del operador). Conviene resolverlas por separado.

Para los presupuestos personalizados, la aplicación debe permitir que el cliente seleccione productos del catálogo y arme con ellos una solicitud de cotización. Ahora bien, la lógica que calcula el presupuesto no debe residir en el dispositivo: los precios, las promociones y los impuestos varían entre Colombia, Chile y México y cambian con el tiempo, por lo que ese cálculo pertenece al servidor de la empresa. La aplicación actúa entonces como cliente de una API REST: envía la solicitud con los productos seleccionados y recibe como respuesta el presupuesto ya calculado. Para este consumo de API externa el módulo presenta a Retrofit, el cliente REST para Android y Java desarrollado por Square, que simplifica la definición de las peticiones y el manejo de sus respuestas.

Como toda operación de red, la consulta al servicio de cotización no puede ejecutarse en el hilo principal de la aplicación. Android supervisa las operaciones de ese hilo y, cuando una tarea lo ocupa más de cinco segundos, presenta al usuario el mensaje «La aplicación no responde», con la opción de forzar el cierre. Para evitarlo, la petición se resuelve como tarea asíncrona: el trabajo de red se ejecuta en un hilo secundario dentro del método doInBackground() y, al finalizar, el método onPostExecute() actualiza la interfaz con el presupuesto recibido. De esta manera la pantalla permanece fluida mientras el servidor procesa el cálculo.

Para la atención por un operador comercial, la solución adecuada es incorporar un canal de conversación dentro de la aplicación. Aquí resulta pertinente un servicio de tipo bound: la pantalla de atención se enlaza al servicio mediante bindService(), lo que habilita una interfaz cliente-servidor a través de la cual los componentes pueden enviar solicitudes y obtener respuestas, exactamente el tipo de interacción que exige una conversación. Si el cliente continúa navegando por otras secciones mientras espera, un servicio en segundo plano puede mantener la escucha de los mensajes del operador y avisar mediante una notificación cuando llega una respuesta, de modo que el usuario siempre sea atendido cuando lo requiera.

En síntesis, el equipo de desarrollo cumple el objetivo integrando la aplicación con los servicios REST del backend —un servicio de cotización consumido con Retrofit y ejecutado fuera del hilo principal— y sosteniendo la comunicación con el operador a través de servicios, el componente que el módulo presenta precisamente para procesos de comunicación de larga duración.

## Consigna 2: registro de las últimas cinco categorías visitadas

La propia consigna descompone el requerimiento en tres partes: captar las preferencias, almacenarlas para su envío periódico al departamento de Marketing y realizar el estudio respectivo. Cada parte se resuelve en una capa distinta.

Captar las preferencias. La aplicación conoce el momento exacto en que el usuario ingresa a una categoría, porque ese ingreso ocurre a través de la navegación entre actividades trabajada en el módulo anterior. Basta instrumentar ese punto: cada vez que se abre la pantalla de una categoría se registra su identificador. Para mantener «siempre las últimas 5», la estructura adecuada es una lista con comportamiento de cola de tamaño fijo: al ingresar a una sexta categoría, la más antigua sale y la nueva entra; si el usuario repite una categoría ya registrada, esta se reposiciona como la más reciente para evitar duplicados.

Almacenar las preferencias. El módulo presenta varios mecanismos de almacenamiento local y el criterio de selección es la naturaleza del dato. Las últimas cinco categorías son un dato pequeño, de estructura simple, asociado a la sesión del usuario: exactamente el escenario de las shared preferences, el almacenamiento de pares clave-valor que Android persiste en ficheros XML dentro del directorio de la aplicación. La colección se obtiene con getSharedPreferences() en modo MODE_PRIVATE —los modos de lectura y escritura globales quedaron en desuso desde la API 17, por el riesgo de pérdida irreversible de datos ante un mal uso por parte de otras aplicaciones—. La lista se guarda serializada bajo una clave única mediante el editor de la colección: edit(), luego putString() y la confirmación con commit(); para recuperarla se utiliza getString() indicando un valor por defecto en caso de que la clave aún no exista.

Si la empresa exigiera además conservar el historial completo de visitas —todas las categorías y productos vistos, con su fecha—, ese volumen y esa necesidad de consulta justifican una base de datos local SQLite, el motor liviano y sin servidor que Android gestiona a través de la clase SQLiteOpenHelper y sus métodos onCreate() y onUpgrade(); o bien Room, la librería de los Android architecture components que ofrece una capa de abstracción sobre el mismo motor mediante anotaciones como @Entity, @Dao y @Query. Y si otra aplicación de la misma empresa necesitara acceder a esos datos, la vía correcta sería exponerlos mediante un Content Provider, la herramienta del módulo destinada específicamente a intercambiar datos entre aplicaciones que los resguardan de forma independiente.

Realizar el estudio. El análisis de las categorías más visitadas y los productos más vistos no se ejecuta en el teléfono de cada cliente: se realiza en el servidor, donde se consolida la información recibida desde todos los dispositivos. Con los datos centralizados, el departamento de Marketing puede llevar el registro por cliente que exige el requerimiento y construir sus reportes. El rol de la aplicación móvil es captar y entregar datos fieles y oportunos mediante el envío periódico, cuyo mecanismo se desarrolla en la consigna siguiente.

## Consigna 3: envío de información en segundo plano y en formato JSON

El tercer requerimiento impone tres condiciones al proceso de envío de las categorías favoritas: no debe interactuar con la persona, no debe bloquear el uso de la aplicación aunque la conexión esté lenta, y la información debe viajar en formato JSON, tal como lo exige el equipo de backend.

El punto de partida es la restricción ya mencionada del hilo principal: todo proceso de alto costo ejecutado allí bloquea la interfaz y los demás componentes, y pasados cinco segundos el sistema ofrece cerrar la aplicación. Una transmisión sobre una conexión lenta es el caso típico, de modo que el envío debe ejecutarse siempre en segundo plano.

El módulo presenta dos herramientas para ello y la propia consigna orienta la elección. Las AsyncTask resuelven operaciones puntuales asociadas a una pantalla: hacen el trabajo pesado en doInBackground() y entregan el resultado a la interfaz en onPostExecute(). Los servicios, en cambio, son componentes que ejecutan operaciones de larga duración en segundo plano, sin suministrar interfaz de usuario, e incluso continúan ejecutándose cuando el usuario sale de la aplicación o utiliza otra. Dado que el requerimiento pide expresamente un proceso que no interactúe con la persona, el componente adecuado es un servicio, y dentro de su clasificación, uno de tipo background: aquel cuya condición de ejecución no es evidenciada por el usuario. El servicio toma de las shared preferences la lista de las últimas cinco categorías, la transmite al servidor y se detiene por sí mismo, siguiendo el ciclo de vida iniciado con startService(). Si la conexión está lenta o no disponible, el servicio demora o pospone el envío y lo reintenta más tarde, sin que la experiencia de uso se vea afectada. Cabe agregar el criterio del módulo sobre servicios y subprocesos: si dentro del servicio se ejecutan operaciones intensivas o de bloqueo —como esta transmisión—, corresponde crear un subproceso dentro del propio servicio para regular esas condiciones.

En cuanto al formato, JSON es la notación estándar de intercambio de las API REST: liviana, legible e independiente del lenguaje, lo que permite que una aplicación Android escrita en Java se comunique sin fricción con el backend de la empresa. Android incluye soporte nativo para construir estos documentos mediante las clases JSONObject y JSONArray. El servicio arma un objeto como el siguiente y lo envía en el cuerpo de una petición POST al endpoint que defina el equipo de backend:

{"cliente": "c-10245", "pais": "CL", "categorias": ["muebles-living", "iluminacion", "dormitorio", "cocina", "exterior"], "generadoEl": "2026-07-06T21:30:00Z"}

De esta manera se responde al requerimiento completo: un servicio en segundo plano garantiza el envío sin interacción y sin bloqueo, y la serialización con JSONObject satisface la exigencia de formato del equipo de backend.

## Conclusión

Los tres requerimientos de «E-commerce para todos C.A.» se resuelven combinando de manera coherente los contenidos del Módulo 3. El consumo de API REST con Retrofit conecta la aplicación con la lógica comercial del servidor para calcular los presupuestos personalizados, y los servicios —bound para la conversación con el operador, background para el envío silencioso— sostienen los procesos que deben vivir fuera de la interfaz. Las shared preferences, elegidas por la naturaleza pequeña y de clave-valor del dato, permiten captar y conservar las últimas cinco categorías entre sesiones, con SQLite, Room y el Content Provider como escalamientos disponibles si el volumen o el intercambio entre aplicaciones lo exigieran. Finalmente, la serialización en JSON con las clases nativas de Android cierra la integración con el backend.

El hilo conductor del análisis es doble: elegir el mecanismo de almacenamiento según la naturaleza del dato y mantener toda operación costosa fuera del hilo principal, regla que la plataforma refuerza con el mensaje «La aplicación no responde». La correcta asignación de responsabilidades —la aplicación capta, almacena y transmite; el servidor calcula, consolida y analiza— es lo que permite que la aplicación acompañe el crecimiento de la empresa en sus tres países de operación.

## Bibliografía

- Developers. (2021). Descripción general de los servicios. Android Developers. https://developer.android.com/guide/components/services?hl=es-419
- Gómez Oliver, S. (2011). Preferencias en Android I: Shared Preferences. sgoliver.net. http://www.sgoliver.net/blog/preferencias-en-android-i-shared-preferences/
- Google LLC. (2025). Cómo guardar datos de par clave-valor. Android Developers. https://developer.android.com/training/data-storage/shared-preferences
- Google LLC. (2025). JSONObject. Android Developers. https://developer.android.com/reference/org/json/JSONObject
- López Jurado, F. M. (2018). Room, otra forma de crear bases de datos en Android #AndroidMeetsKotlin. Betabeers. https://betabeers.com/blog/room-otra-forma-crear-bases-datos-android-androidmeetskotlin-356/
- Square Inc. (2013). Retrofit. https://square.github.io/retrofit/
