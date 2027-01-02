# Elminage Gothic: Ulm Zakir to Yami no Gishiki — Traducción al castellano (PSP)

Traducción no oficial al español de España de **Elminage Gothic: Ulm Zakir to Yami no Gishiki** (エルミナージュ ゴシック ～ウルム・ザキールと闇の儀式～), dungeon crawler de PSP publicado en Japón por Starfish-SD en 2012.

**Traducción: Glutenkill**

## Capturas

![Título](capturas/titulo.png)
![Botones](capturas/muestra_botones.png)
![Aviso legal](capturas/muestra_aviso.png)

## Estado

**Beta 6.** El juego se puede jugar entero en castellano:

- Diálogos, eventos, opciones y elecciones.
- Objetos, monstruos, hechizos, habilidades, misiones y textos de ayuda.
- Mensajes del sistema (guardar, cargar, Memory Stick, combate…).
- Menús y botones (pueblo, taberna, templo, combate, cofres, opciones, guardado, leyenda del mapa, laboratorio…).
- Pantalla de título con el subtítulo traducido y el crédito de la traducción.
- Pantalla de aviso legal.
- Fuente con tildes, ñ, ¡ y ¿.

Queda en japonés, a propósito, para que todo se vea bien. Son textos que no caben en su espacio, y meterlos obligaría a recolocar la interfaz y quedaría peor:

- Algunos nombres que no caben en su espacio.
- Kanji sueltos de una sola letra (tipos de monstruo, elementos).
- Un par de palabras de una tabla del laboratorio.

## Cómo aplicar el parche

1. Consigue tu propia copia de la ISO japonesa:
   - Nombre: `Elminage Gothic - Ulm Zakir to Yami no Gishiki (Japan)`
   - Código: ULJM06091
   - CRC32: `87A43969`
   - MD5: `287a287dc6ffa4bfd4fcc482842a08bd`
   - SHA-1: `746ba98f3e4d0d47d925d373f04258092e0d3ce1`
2. Aplica `parche/Elminage_Gothic_ES_beta11.xdelta` con **xdelta** (Delta Patcher en PC, o UniPatcher en Android).
3. Juega la ISO resultante.

## Dónde funciona

- **PPSSPP** (probado).
- **PSP o PS Vita con firmware personalizado** (PRO, ME, LME o ARK). Copia la ISO a `ms0:/ISO/`. Si no arranca, cambia el controlador de ISO a Inferno o a NP9660. No funciona con firmware oficial.

## ⚠️ Importante: di «No» a la instalación de datos

Al empezar, el juego ofrece instalar datos en la Memory Stick. **Elige «No» (いいえ).**
La copia que se instala está cifrada y en japonés. Si la instalas, verás los nombres y parte de los menús en japonés.

- Desde una ISO no se nota en la velocidad de carga.
- Si ya la tenías instalada, borra la carpeta `PSP/SAVEDATA/ULJM06091_02_INST`. Tus partidas no se tocan.
- Los botones Sí/No de esa pregunta son del sistema de la PSP y salen en el idioma de la consola.

## Herramientas

En `tools/` están las herramientas hechas para esta traducción, reutilizables para otros juegos de PSP:

- Extracción e inserción de texto (guiones, tablas CSV y ejecutable).
- Edición de la fuente.
- Extracción y edición de imágenes GIM, y redibujado de botones y etiquetas.
- Búsqueda de recortes de sprites.
- Parche para PPSSPP que registra las texturas que usa el juego.

Guía rápida en `tools/LEEME.md` y notas técnicas en `tools/NOTAS_Mps2.md`. Las traducciones (TSV) están en `traduccion/`.

## Historial de cambios

- **beta11:** etiquetas de la ficha y del combate en español (Raza, Sexo, Edad, FUE, INT, PIE…, escuelas de magia, tipos de criatura, estados); cabeceras de menús traducidas (NOMBRE, OBJETO, TIPO, CANT, LISTA DE EVENTOS, LISTA DE TRAMPAS…); nombres completos de objetos, clases, razas, tarot, estados y trampas; abreviaturas de clase y alineamiento en español; lista de músicas traducida; descripciones de eventos sin palabras partidas; habilidades que quedaban en japonés.
- **beta11:** nombres completos de objetos, hechizos y ayudas (sin abreviar: Golpe, Antídoto, Talismán sagrado…); unos 270 textos que estaban ocultos, ya traducidos (llaves, pisos, tarot, cambios de clase); coma corregida; arreglado un fallo que descolocaba columnas de las tablas.
- **beta9:** letra estrecha de 7 píxeles: los textos ya no se salen de las cajas; diálogos repartidos de nuevo para aprovechar el espacio.
- **beta8:** objetos que faltaban en tiendas y cofres; etiquetas de la ficha (Raza, Sexo, Edad…); descripción del primer evento; «días después» al entrar en la mazmorra.
- **beta7:** avisos de instalar, guardar y cargar con Sí/No en español; nombres de quién habla; mensajes de combate, trampas y estados; «¡Ataque sorpresa!»; frases que quedaban a medias en japonés.
- **beta6:** primera versión publicada.

**Al actualizar:** si instalaste los datos del juego, bórralos (Datos guardados > instalación de Elminage Gothic); si no, el juego sigue usando los textos antiguos.

## Créditos

- **Traducción, edición de imágenes y herramientas:** Glutenkill
- Juego original © Starfish-SD

Traducción hecha por fans y sin ánimo de lucro. No se distribuye ninguna parte del juego, solo el parche. Si te gusta, apoya a sus creadores.
