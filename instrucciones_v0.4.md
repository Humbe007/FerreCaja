# Entorno virtual en FerreCaja

Sirve para que cada proyecto tenga sus propias librerías y otra persona pueda instalarlo igual.

## Pasos (en la terminal, dentro de FerreCaja)
- [ H ] 1. Crear el entorno: python -m venv .venv
- [ H ] 2. Activarlo: .venv\Scripts\activate → aparece (.venv) al inicio de la línea. Si PowerShell no te deja, usa la terminal CMD.
- [ H ] 3. Agregar .venv/ a .gitignore ANTES del commit.
- [ H ] 4. Instalar rich con pip.
- [ H ] 5. Mostrar tu inventario como tabla con rich (código, nombre, precio y stocSk).
- [ H ] 6. Guardar las librerías: pip freeze > requirements.txt
- [ H ] 7. Commit y push. En GitHub debe verse requirements.txt, pero no la carpeta .venv.

## Prueba final
Borra la carpeta .venv, créala de nuevo e instala con: pip install -r requirements.txt

## Terminado cuando
FerreCaja funciona después de la prueba final y sabes decir por qué .venv no se sube a GitHub.