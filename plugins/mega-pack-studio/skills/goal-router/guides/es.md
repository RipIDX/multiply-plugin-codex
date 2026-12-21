# Mega Pack Studio · Español

[Русский](ru.md) · [English](en.md) · [简体中文](zh-CN.md)

## Instalación y primera prueba

Ejecuta estos comandos en un entorno con Codex CLI y abre una sesión nueva.

```sh
codex plugin marketplace add RipIDX/multiply-plugin-codex
codex plugin add mega-pack-studio@mega-pack
codex plugin list
```

Desde el móvil puedes pedirle a Codex que ejecute los comandos en el chat del proyecto. Necesita acceso a los archivos y al terminal. La instalación se aplica al perfil de Codex de ese entorno. Prueba «Crea una página para un curso de Blender». Solo hace falta diseño web. Si también pides un modelo nuevo, primero se creará el modelo.

## Añadir tus propios plugins

Escribe «Usa el plugin instalado csv-export para exportar tablas a CSV. Excluye la lectura y el análisis». Para uno nuevo, adjunta el ZIP y pide «Añade e instala este plugin para exportar tablas». La carpeta o el ZIP debe contener un solo plugin con `.codex-plugin/plugin.json`. Comprueba el origen, los comandos, los hooks y las conexiones antes de instalarlo.

Para probar el ejemplo manualmente, ejecuta estos comandos desde la raíz del repositorio clonado con Python 3.9 o posterior.

```sh
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py add examples/csv-export --when "Exportar una tabla a CSV" --exclude "Leer CSV"
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py install csv-export
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py list
```

Puedes sustituir la carpeta de ejemplo por la ruta del ZIP. El comando `add` copia los archivos y guarda la regla. El comando `install` instala el plugin en tu perfil de Codex. Abre otra sesión. Para un plugin ya instalado basta con `link`. Si repites el comando, reemplazarás la regla.

```sh
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py link csv-export --when "Exportar CSV" --exclude "Solo análisis"
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py unlink csv-export
```

El último comando elimina solo la regla de selección. Codex aún puede elegir plugins instalados por separado. Las reglas se aplican al proyecto actual. Conserva la carpeta `.mega-pack/` en su sitio y exclúyela de Git en otros proyectos. Sin acceso a archivos, la regla dura solo durante la conversación. Si algo falla, revisa `codex plugin list`, el directorio actual y el acceso al servicio.

## Comprobar compatibilidad

Pide «Comprueba la compatibilidad de los plugins y las habilidades» o adjunta un ZIP. Ejecuta el comando desde la raíz del repositorio. Sin ruta revisa el paquete principal y los plugins de .mega-pack/plugins. Puedes indicar una carpeta de plugin, un ZIP o un archivo SKILL.md. Los errores bloquean la importación y la instalación. Revisa las advertencias. La prueba no ejecuta el código del plugin ni verifica el acceso a servicios.

```sh
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py check
```
