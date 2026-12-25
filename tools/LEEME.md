# Herramientas — Elminage Gothic (PSP)

Python 3 con `pycdlib`, `numpy`, `Pillow`, `opencv-python` y `websocket-client`.

## Texto
| Herramienta | Uso |
|---|---|
| `elminage_text.py` | `extract SCP.BIN salida.tsv` / `insert SCP.BIN trad.tsv SCP_nuevo.BIN` — guiones (diálogos). Codifica tildes. |
| `merge_unicos.py` | Aplica traducciones de textos únicos a todas sus apariciones. |
| `check_len.py` | Lista traducciones que no caben. |
| `fix_signos.py` | Quita ¡¿ en las frases que se pasan de longitud. |
| `etc_csv_text.py` | Tablas CSV de ETC.BIN (objetos, monstruos, hechizos…). |
| `eboot_text.py` | Cadenas del ejecutable descifrado (`extract`, `extract_nl` multilínea, `insert`). |
| `iso_replace.py` | Sustituye un archivo dentro de la ISO (mismo tamaño). |

## Fuente e imágenes
| Herramienta | Uso |
|---|---|
| `font_accents.py` | Dibuja á é í ó ú ñ ¡ ¿ en la fuente de ANIME.BIN. |
| `gimraw_lib.py` / `gimraw_extract.py` | Leer/escribir/extraer imágenes GIM sin cabecera (ANIME/BTL/3DPARTS). |
| `ui_view.py`, `ui_rows.py` | Vistas de hojas de botones con filas numeradas. |
| `ui_relabel.py` | Reescribe botones y cajas (config TSV en `traduccion/ui_tr/`). |
| `layout_rects.py`, `rects_on_sheet.py` | Saca la tabla de recortes de sprites y la dibuja sobre una hoja. |
| `logo_text.py` | Texto con contorno sobre el logo (título y crédito). |
| `omikuji_card.py` | Carta de la habilidad Augurio. |
| `img_text.py` | Sustituye texto pintado sobre imágenes (p. ej. LOADING → CARGANDO). |
| `cell_detect.py`, `label_detect.py`, `button_detect.py` | Detectores automáticos (experimentales). |

## Emulador (PPSSPP sin pantalla)
| Herramienta | Uso |
|---|---|
| `ppsspp_parche.diff` | Parche para PPSSPP v1.19.3: volcado del EBOOT descifrado y registro de texturas/UV (`/tmp/texlog.txt`, `/tmp/uvlog.txt`). |
| `ppsspp_ctl.py` | Control por el depurador websocket (botones, esperas, capturas de VRAM). |
| `ram_dump.py`, `tex_dump.py`, `tex_find.py` | Volcado de RAM, texturas y búsqueda de texturas en los archivos. |

Detalles de formatos en `NOTAS_Mps2.md`.
