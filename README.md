# Xenosaga Episode I en español para Project Zohar

**Versión 1.0 RC3** · Adaptación de Dogratish con autorización de Jin Kisaragi

[Descargar el mod para PC](https://github.com/dogratish/Xenosaga-I-Zohar-ES/releases/download/v1.0-rc3/Xenosaga_I_Zohar_ES_v1.0-RC3.zip) · [Notas de la versión](https://github.com/dogratish/Xenosaga-I-Zohar-ES/releases/tag/v1.0-rc3)

Esta adaptación recupera 1.507 entradas de la traducción española de Jin Kisaragi para menús, combates y otras interfaces que el port de PC gestiona por separado.

## Requisitos

- [Project Zohar](https://github.com/OpokXeno/project-zohar) configurado para Episode I. Versiones de referencia 0.1.2 y 0.3.1.
- Una copia de Xenosaga Episode I para EE. UU. (SLUS-20469) con la traducción de Jin Kisaragi aplicada antes de la conversión.

## Instalación

1. Descargá **Xenosaga_I_Zohar_ES_v1.0-RC3.zip** desde el enlace de arriba. Los archivos automáticos «Source code» contienen la documentación y el verificador.
2. Extraé el ZIP y conservá la carpeta completa.
3. En **Mods**, añadí la carpeta **jin-zohar-1.0-rc3** que contiene directamente el archivo **mod.toml**.
4. Desactivá cualquier versión anterior de esta adaptación. Activá la RC3 e iniciá Episode I.

Para desinstalarla, desactivá el mod desde el gestor. Podés eliminar la carpeta después.

## Estado y verificación

La RC3 es una versión candidata. Pueden quedar textos en inglés y problemas de visualización. Para comprobar la integridad del ZIP, compará su SHA-256 con [la huella publicada](SHA256SUMS.txt) o ejecutá el verificador desde esta carpeta con Python 3.

```powershell
py -3 verificar.py "Xenosaga_I_Zohar_ES_v1.0-RC3.zip"
```

## Créditos

- **Jin Kisaragi** realizó la traducción original al español y autorizó la distribución de esta adaptación.
- **Dogratish** adaptó la traducción a Project Zohar con asistencia de IA para extraer, asociar y adaptar los textos. Según Jin, la traducción original también contó con asistencia de IA.

Este proyecto independiente no está afiliado a los desarrolladores de Project Zohar ni cuenta con su respaldo oficial. La descarga incluye únicamente el mod y sus instrucciones. Los derechos del juego pertenecen a sus respectivos titulares.


## Compatibilidad con 0.3.1

El archivo LEEME.txt queda fuera de la carpeta del mod para que pase la validación de Zohar 0.3.1. El manifiesto y las seis tablas se conservan byte por byte. Se comprobaron los 1.507 identificadores y la carga de las tablas con zmod de Linux en aislamiento usando el paquete de textos del port, idéntico al de Windows. Queda pendiente probar el juego en ejecución.
