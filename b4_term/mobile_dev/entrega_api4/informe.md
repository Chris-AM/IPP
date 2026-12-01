---
trabajo: Individual
modulo: 4
asignatura: Programación Móvil
ra: "Seleccionar servicios de backend as a service para dotar a una aplicación Android de comunicación en tiempo real, persistencia en la nube y autenticación, y describir el proceso de publicación en Google Play Store."
docente: Michael Belmar
fecha: 06/07/2026
estudiante: Christian Aránguiz
carrera: Técnico en Programación
salida: "Actividad práctica – Módulo 4 – Aránguiz_Christian.docx"
---

## Introducción

El desarrollo llega a su etapa final. Las actividades anteriores dejaron resueltos los aspectos funcionales de la aplicación: pantallas y navegación, listados personalizados, almacenamiento local y comunicación con el backend en segundo plano. Lo que corresponde ahora es incorporar las funcionalidades que la vuelven robusta y segura, y prepararla para llegar a los usuarios finales.

En ese contexto, la gerencia decide crear una especie de foro para que los clientes se realicen preguntas entre sí, conozcan opiniones sobre los productos y se ayuden mutuamente ante inconvenientes con los productos o el servicio de postventa. A ese requerimiento se suman otros tres: que la información de todos los usuarios persista y esté disponible en todo momento, que solo los usuarios registrados puedan realizar compras y que la aplicación se publique en la Play Store de Google.

Para responderlos, el informe se apoya en las herramientas de desarrollo del Módulo 4 y, en particular, en el modelo de backend as a service que ofrece la plataforma Firebase, complementado con el proceso oficial de publicación en Google Play.

## Consigna 1: herramienta para construir el foro

Sin entrar en la lógica interna del foro, la herramienta adecuada para sostenerlo es Firebase Realtime Database, la base de datos que Firebase ofrece como servicio en la nube.

La primera razón es funcional: un foro es, en esencia, información que muchos usuarios producen y consumen simultáneamente, y la característica central de Realtime Database es justamente la sincronización en tiempo real. Los datos se almacenan en la nube y todo cambio se refleja y sincroniza con todas las aplicaciones cliente conectadas a la base: cuando un cliente publica una pregunta o una respuesta, el resto la ve reflejada de inmediato, sin que el equipo tenga que construir mecanismos propios de actualización.

La segunda razón es de arquitectura: Firebase opera como backend as a service, de modo que la empresa no necesita programar ni operar un backend propio para el foro. La base es NoSQL y almacena los datos como un árbol JSON —el mismo formato de intercambio que la aplicación ya emplea para comunicarse con el equipo de backend—, y sus API se integran con facilidad en aplicaciones Android desarrolladas en Java.

Existe además un antecedente que refuerza la elección: Firebase nació en 2012 precisamente como una API para conectar chats, es decir, para resolver conversaciones entre usuarios en tiempo real, que es la naturaleza exacta de un foro de preguntas y respuestas. Como complemento, el servicio Firebase Cloud Messaging permite enviar notificaciones push a los participantes —por ejemplo, avisar al autor de una pregunta que recibió una respuesta—, notificaciones automáticas «de negocio» que se configuran desde el propio backend de Firebase.

## Consigna 2: persistencia de la información disponible en todo momento

La gerencia exige que la información de todos los usuarios, hayan comprado o no, persista y esté disponible en todo momento. Para fundamentar la respuesta conviene descomponer la exigencia en sus dos partes.

La primera parte —que la información de todos los usuarios persista— descarta las soluciones puramente locales. Los mecanismos de almacenamiento del dispositivo vistos en el módulo anterior guardan datos en el teléfono de cada cliente: sirven para las preferencias de ese usuario, pero no pueden consolidar la información de todos los usuarios de la empresa ni sobrevivir a la pérdida o cambio del dispositivo. La persistencia que se pide exige una base centralizada en la nube, y Firebase Realtime Database responde exactamente a esa necesidad: los datos se almacenan como objetos JSON en la nube de Firebase y quedan asociados a cada usuario, con independencia del equipo desde el que se conecte.

La segunda parte —disponible en todo momento— es donde Realtime Database ofrece su argumento más fuerte. La filosofía del servicio es la persistencia local de los datos: aun cuando el dispositivo pierde la conexión, los eventos se siguen activando y la aplicación continúa operando sobre su copia local; una vez que se recupera la conexión, los cambios locales se sincronizan automáticamente con las actualizaciones remotas ocurridas mientras el cliente estuvo desconectado. Es decir, la disponibilidad se garantiza en ambos extremos: en la nube, porque los datos persisten centralizados; y en el cliente, porque una conexión inestable no interrumpe la experiencia de uso.

Para que esta base acompañe el crecimiento de la empresa, la propia documentación del servicio recomienda cuidar la estructura del árbol JSON: evitar la anidación profunda de datos —aunque se admiten hasta 32 niveles, recuperar un nodo implica recuperar todos sus nodos secundarios y los permisos concedidos sobre un nodo alcanzan a todo lo que contiene—, compactar las estructuras en rutas de acceso independientes, a la manera de una normalización, para descargarlas de forma eficaz en llamadas separadas, y crear datos escalables mediante la fragmentación de la base en varias instancias, lo que aporta balanceo de carga y optimiza el rendimiento.

Finalmente, si la información de los usuarios evolucionara hacia estructuras más complejas, el mismo ecosistema ofrece Cloud Firestore, base NoSQL organizada en documentos agrupados en colecciones, con campos de tipos diversos y subcolecciones; y Firebase Storage para cargar y descargar de forma segura el contenido multimedia generado por los usuarios, sin importar la calidad de la red. La propuesta, en síntesis, es alojar la información de los usuarios en el backend as a service de Firebase, que garantiza a la vez la persistencia centralizada y la disponibilidad permanente que la gerencia exige.

## Consigna 3: sistema de autenticación para las compras

Para que solo los usuarios registrados puedan comprar, la propuesta es implementar la autenticación con Firebase Authentication, y el fundamento se apoya en tres argumentos.

Primero, la completitud del servicio. Firebase Authentication proporciona la funcionalidad de un backend de autenticación ya construido, SDK fáciles de usar y bibliotecas de interfaz de usuario listas para autenticar usuarios en la aplicación. El equipo no necesita desarrollar el manejo de credenciales —una de las piezas más delicadas y riesgosas de construir a mano—, sino integrarlo. Los usuarios pueden autenticarse con su correo electrónico y contraseña, con su número de teléfono o con proveedores de identidad federada populares como Google, Facebook o Twitter, y el servicio se apoya en los estándares de la industria OAuth 2.0 y OpenID Connect, lo que da garantías de interoperabilidad y seguridad auditadas por toda la industria.

Segundo, el flujo de verificación. Cuando el usuario accede, la aplicación obtiene sus credenciales —correo y contraseña, o un token OAuth del proveedor federado— y las pasa al SDK de Firebase Authentication; el backend de Firebase las verifica y responde al cliente otorgando o negando el acceso. Con la respuesta correcta, la aplicación dispone de la información básica del perfil y de un token de autenticación. Aplicado al requerimiento, el flujo de compra queda condicionado a la existencia de una sesión verificada: un usuario no autenticado puede navegar el catálogo, pero al intentar comprar la aplicación lo dirige al registro o al inicio de sesión.

Tercero, la coherencia con el resto de la solución. El token de autenticación permite controlar el acceso del usuario a los datos almacenados en los productos de Firebase, según las reglas definidas al crear la base: la integración entre Authentication y Realtime Database define quién tiene acceso a qué datos y cómo accede a ellos. De este modo, la misma identidad que habilita la compra protege la información personal de la consigna anterior —cada usuario solo lee y escribe lo que las reglas le permiten— e identifica a los participantes del foro de la consigna 1. Un único sistema de identidad sostiene, con el mismo fundamento, los tres requerimientos.

## Consigna 4: proceso de publicación en la Play Store

La publicación en la Play Store de Google es un proceso administrado a través de Google Play Console, que se puede detallar en los siguientes pasos.

Primero, crear la cuenta de desarrollador en Google Play Console, aceptando el acuerdo de distribución y pagando la tarifa de registro única de 25 dólares. Esta cuenta es la que administra todas las aplicaciones que la empresa publique.

Segundo, preparar la versión de lanzamiento de la aplicación. Aquí interviene directamente Gradle, el sistema de compilación oficial de Android estudiado en el módulo: con él se construye el artefacto de distribución en su variante de lanzamiento (release), hoy en el formato Android App Bundle (.aab), que la tienda utiliza para generar los APK optimizados para cada dispositivo. El artefacto debe ir firmado digitalmente con una clave de firma resguardada en un keystore; Google recomienda delegar la gestión de esa clave en la firma de aplicaciones de Play (Play App Signing). En esta etapa también se define el identificador único del paquete y la versión de la aplicación.

Tercero, crear la aplicación en Play Console y completar la ficha de Play Store: nombre, descripción breve y completa, ícono, gráfico destacado y capturas de pantalla. Esta ficha es la carta de presentación con la que los clientes encontrarán y descargarán la aplicación cuando comience la promoción.

Cuarto, completar las declaraciones obligatorias: el cuestionario de clasificación de contenido, la definición del público objetivo, la declaración de seguridad de los datos —qué información recopila la aplicación, con qué fin y si se comparte, algo especialmente relevante en nuestro caso, que maneja datos de usuarios y compras— y la URL de la política de privacidad.

Quinto, configurar los países de distribución y el modelo de precios, que para esta aplicación de comercio electrónico corresponde a la descarga gratuita.

Sexto, subir el Android App Bundle a un canal de pruebas antes de exponerlo a los clientes: Play Console ofrece los canales de prueba interna, cerrada y abierta, que permiten validar la aplicación con grupos crecientes de usuarios reales y corregir a tiempo.

Séptimo, promover la versión al canal de producción y enviarla a revisión. El equipo de Google evalúa el cumplimiento de las políticas de la tienda, proceso que puede tomar desde horas hasta algunos días, y una vez aprobada, la aplicación queda publicada y disponible para su descarga.

Por último, la publicación no es un evento único sino un ciclo: cada actualización repite la construcción y firma del artefacto con una versión incremental, y la consola provee estadísticas e informes que permiten monitorear instalaciones, errores y opiniones de los clientes.

## Conclusión

Los requerimientos de esta etapa final se resuelven con una decisión de arquitectura coherente: adoptar Firebase como backend as a service. La Realtime Database sostiene el foro con su sincronización en tiempo real y responde a la exigencia de persistencia disponible en todo momento gracias a su almacenamiento en la nube y su persistencia local sin conexión; Firebase Authentication aporta el sistema de registro que condiciona las compras a usuarios verificados, sobre estándares como OAuth 2.0 y OpenID Connect; y ambos servicios se integran mediante reglas de acceso, de modo que una única identidad protege los datos, habilita las compras e identifica a los participantes del foro. Todo ello sin que el equipo deba construir y operar un backend propio, lo que reduce riesgo, costo y tiempo de desarrollo.

El proceso de publicación en la Play Store, apoyado en Gradle para construir y firmar el artefacto de lanzamiento, cierra el ciclo completo del desarrollo: la aplicación que comenzó como un proyecto con una pantalla de bienvenida termina como un producto robusto, seguro y distribuido en la tienda oficial, al alcance de los clientes de la empresa.

## Bibliografía

- Firebase. (2023). Firebase Realtime Database. https://firebase.google.com/docs/database?hl=es-419
- Firebase. (2023). Estructura tu base de datos. https://firebase.google.com/docs/database/web/structure-data?hl=es-419
- Firebase. (2023). Firebase Authentication. https://firebase.google.com/docs/auth/?hl=es-419
- Google LLC. (2025). Configura tu compilación. Android Developers. https://developer.android.com/build?hl=es-419
- Google LLC. (2025). Acerca de los Android App Bundles. Android Developers. https://developer.android.com/guide/app-bundle?hl=es-419
- Google LLC. (2025). Cómo publicar tu app. Android Developers. https://developer.android.com/studio/publish?hl=es-419
