# AgroPrecision - Calculadora de Fertilización NPK

Módulo en Python para calcular dosis comerciales de fertilizantes (kg/ha) a partir de los requerimientos nutricionales del cultivo, el análisis químico de suelo y la eficiencia de absorción.

## Demo de GitHub Agentic Workflows

El workflow `demo-triage-fix` analiza issues etiquetados con `agentic-demo`, reproduce el problema con las pruebas y propone una corrección mediante un pull request. El bug intencional está en el cálculo: una disponibilidad del suelo superior a la demanda produce una dosis negativa.

Para compilar el workflow desde un repositorio que tenga instalada la extensión `gh-aw`:

```sh
gh aw compile .github/workflows/demo-triage-fix.md
```

Las pruebas base se ejecutan con `python -m unittest discover -s tests`.
