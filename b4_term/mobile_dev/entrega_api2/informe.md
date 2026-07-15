---
trabajo: Individual
modulo: 2
asignatura: Programación Móvil
ra: "Aplicar la navegación entre actividades mediante intents y construir listas personalizadas en Android utilizando un adaptador propio."
docente: Michael Belmar
fecha: 11/06/2026
estudiante: Christian Aránguiz
carrera: Técnico en Programación
salida: "Actividad práctica – Módulo 2 – Aránguiz_Christian.docx"
---

## Introducción

Esta actividad da continuidad al desarrollo de la aplicación «Weather App», iniciada en la Actividad 1. En aquella primera etapa se construyó la pantalla principal de la aplicación, con un mensaje de bienvenida y dos botones —«Pronóstico actual» y «Listado de ciudades»— que quedaron preparados para habilitar las funcionalidades posteriores.

El objetivo de la presente actividad es desarrollar la pantalla de listado de ciudades. Para ello se incorpora una nueva pantalla a la aplicación, se habilita la navegación hacia ella desde el botón «Listado de ciudades» de la pantalla principal y se construye una lista personalizada que muestra cinco ciudades, cada una con su nombre y su país. El desarrollo se realiza en lenguaje Java, sobre Android Studio, aplicando los conceptos de intents, actividades y adaptadores correspondientes al Módulo 2.

## Desarrollo

El primer paso consistió en crear una nueva actividad, denominada `ListActivity`, que representa la pantalla de listado de ciudades. Al generarla mediante el asistente de Android Studio, la actividad queda automáticamente declarada en el archivo `AndroidManifest.xml`, requisito indispensable para que el sistema pueda iniciarla.

Para habilitar la navegación, en la clase `MainActivity` se obtiene el botón «Listado de ciudades» a través de su identificador y se le asocia un escuchador de eventos (`setOnClickListener`). Al presionarlo, se crea un intent explícito que indica la actividad de destino y se invoca el método `startActivity`, con lo cual la aplicación transita desde la pantalla principal hacia la nueva pantalla.

![Imagen 1: Muestra en la clase MainActivity el código de navegación: se obtiene el botón por su identificador, se le asigna un onClickListener y, dentro de este, se crea un intent explícito hacia ListActivity y se invoca startActivity.](img/imagen1.png)

Para representar la información de cada ciudad se definió una clase modelo, `Ciudad`, que almacena dos atributos: el nombre y el país. A continuación, se construyó un adaptador personalizado, `MyAdapter`, que extiende de `BaseAdapter`. Su método `getView` es el encargado de inflar el diseño de cada fila y asignar los datos correspondientes; además, reutiliza las vistas mediante el parámetro `convertView` para optimizar el desplazamiento de la lista.

![Imagen 2: Presenta la clase MyAdapter, un adaptador personalizado que extiende de BaseAdapter. En el método getView se infla el layout de cada fila, se obtienen sus vistas y se cargan el nombre y el país de cada ciudad.](img/imagen2.png)

El diseño de cada fila se definió en un layout personalizado, `list_item.xml`, compuesto por dos campos de texto: uno para el nombre de la ciudad y otro para el país. Este layout es el que el adaptador infla para cada elemento de la lista.

![Imagen 3: Muestra el layout personalizado list_item.xml, que define la estructura de cada fila de la lista con dos campos de texto: el nombre de la ciudad y el país.](img/imagen3.png)

Finalmente, en la actividad `ListActivity` se preparó la colección con las cinco ciudades seleccionadas, se obtuvo la referencia al `ListView` declarado en el layout `activity_list.xml` y se le asignó una instancia del adaptador personalizado mediante el método `setAdapter`. De este modo, el adaptador genera una fila por cada ciudad de la colección.

![Imagen 4: Presenta la clase ListActivity, donde se crea la colección de cinco ciudades, se obtiene el ListView por su identificador y se le asigna el adaptador personalizado con setAdapter.](img/imagen4.png)

Con todo lo anterior integrado, la aplicación se compiló y ejecutó sobre el emulador. Al presionar el botón «Listado de ciudades» en la pantalla principal, la aplicación navega correctamente a la pantalla de listado, donde se despliegan las cinco ciudades con su nombre y país.

![Imagen 5: Evidencia la aplicación en ejecución sobre el emulador, mostrando la pantalla de listado con las cinco ciudades (Santiago, Buenos Aires, Lima, Madrid y Ciudad de México), cada una con su nombre y país, renderizadas por el adaptador personalizado.](img/imagen5.png)

## Conclusión

En esta actividad se amplió la aplicación «Weather App» incorporando su segunda pantalla y la navegación entre actividades. Se habilitó el botón «Listado de ciudades» que había quedado dispuesto en la Actividad 1, dando continuidad y coherencia al desarrollo iniciado previamente.

Se aplicaron los conceptos centrales del módulo: el uso de un intent explícito para navegar entre actividades, la declaración de la nueva actividad en el manifiesto y, especialmente, la construcción de una lista personalizada mediante un adaptador propio. La combinación de la clase modelo `Ciudad`, el layout `list_item.xml` y el adaptador `MyAdapter` permitió mostrar cada elemento con un formato propio, en lugar de una presentación genérica.

De esta manera, la actividad cumple con los objetivos planteados y consolida el manejo de la navegación y de las listas personalizadas, elementos fundamentales del desarrollo de aplicaciones Android.

## Bibliografía

- Google LLC. (2025). Intents y filtros de intents. Android Developers. https://developer.android.com/guide/components/intents-filters
- Google LLC. (2025). Introducción a las actividades. Android Developers. https://developer.android.com/guide/components/activities/intro-activities
- Google LLC. (2025). ListView. Android Developers. https://developer.android.com/reference/android/widget/ListView
- Google LLC. (2025). Cómo crear una lista con RecyclerView y adaptadores. Android Developers. https://developer.android.com/develop/ui/views/layout/recyclerview
