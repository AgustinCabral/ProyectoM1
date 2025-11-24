# Testing con GitHub Copilot - Funciones Financieras

## 📋 Descripción del Proyecto

Este proyecto implementa pruebas unitarias para un módulo de funciones financieras (`finance.py`) utilizando **pytest** y **coverage.py**. El objetivo fue crear casos de prueba exhaustivos que cubran tanto escenarios normales como casos extremos.

## 🎯 Funciones Evaluadas

El módulo `finance.py` contiene tres funciones financieras:

| Función | Descripción |
|---------|-------------|
| `calculate_compound_interest(principal, rate, periods)` | Calcula el valor futuro usando interés compuesto |
| `calculate_annuity_payment(principal, rate, periods)` | Calcula el pago periódico de una anualidad |
| `calculate_internal_rate_of_return(cash_flows, iterations)` | Calcula la TIR usando el método Newton-Raphson |

## 🔧 Proceso de Resolución

### 1. Análisis del código fuente
Primero analicé las tres funciones en `finance.py` para identificar:
- Los parámetros de entrada y sus tipos
- Las ramas condicionales (como `if rate == 0` en `calculate_annuity_payment`)
- Casos límite potenciales (valores cero, muy grandes, muy pequeños)

### 2. Diseño de casos de prueba
Diseñé 16 casos de prueba organizados en tres clases de test:
- **TestCompoundInterest**: 6 tests para interés compuesto
- **TestAnnuityPayment**: 5 tests para pago de anualidad
- **TestInternalRateOfReturn**: 5 tests para la TIR

### 3. Implementación de tests
Utilicé **pytest** con clases de test para organizar las pruebas de manera clara y mantenible.

### 4. Medición de cobertura
Usé **coverage.py** con **pytest-cov** para medir el porcentaje de código cubierto por las pruebas.

## ⚠️ Desafíos y Soluciones

### Desafío 1: Inconsistencia en el archivo de pruebas inicial
**Problema**: El archivo `test_finance.py` original importaba una clase `FinanceCalculator` que no existía en `finance.py`.

**Solución**: Reescribí completamente el archivo de pruebas para importar las funciones correctas directamente desde `finance.py`.

### Desafío 2: Valor esperado incorrecto en un test
**Problema**: El test `test_annuity_payment_high_rate` esperaba `575.65` pero el resultado real era `575.83`.

**Solución**: Verifiqué el cálculo matemático y corregí el valor esperado a `575.83`.

### Desafío 3: Cobertura del 93% - Línea no cubierta
**Problema**: La línea 29 (`if derivative == 0: break`) en la función TIR no estaba cubierta, resultando en 93% de cobertura.

**Solución**: Agregué el test `test_irr_zero_derivative` que usa flujos de caja con valores cero (`[-1000, 0, 0, 0]`) para forzar que la derivada sea cero y cubrir esa rama del código.

### Desafío 4: Instalación de dependencias
**Problema**: El comando `pip` no estaba disponible directamente en la terminal.

**Solución**: Utilicé `py -m pip install` para instalar las dependencias correctamente.

## 📊 Métricas Finales

| Métrica | Valor |
|---------|-------|
| **Total de pruebas** | 16 |
| **Pruebas exitosas** | 16 ✅ |
| **Pruebas fallidas** | 0 |
| **Cobertura de código** | **100%** |
| **Líneas de código** | 15 |
| **Líneas cubiertas** | 15 |
| **Tiempo de ejecución** | ~0.08s |

### Distribución de Tests por Función

```
calculate_compound_interest  ████████████████████████  6 tests (37.5%)
calculate_annuity_payment    ████████████████████      5 tests (31.25%)
calculate_internal_rate_of_return ████████████████████  5 tests (31.25%)
```

## 🧪 Casos de Prueba Detallados

### TestCompoundInterest (6 tests)
| # | Test | Tipo | Descripción |
|---|------|------|-------------|
| 1 | `test_compound_interest_normal_case` | Normal | Valores típicos (1000, 5%, 10 años) |
| 2 | `test_compound_interest_one_period` | Normal | Un solo período |
| 3 | `test_compound_interest_zero_rate` | Extremo | Tasa de interés cero |
| 4 | `test_compound_interest_zero_periods` | Extremo | Cero períodos |
| 5 | `test_compound_interest_high_rate` | Extremo | Tasa muy alta (100%) |
| 6 | `test_compound_interest_small_principal` | Extremo | Principal muy pequeño |

### TestAnnuityPayment (5 tests)
| # | Test | Tipo | Descripción |
|---|------|------|-------------|
| 7 | `test_annuity_payment_normal_case` | Normal | Préstamo típico |
| 8 | `test_annuity_payment_zero_rate` | Especial | Tasa cero (rama if) |
| 9 | `test_annuity_payment_one_period` | Normal | Un solo período |
| 10 | `test_annuity_payment_high_rate` | Extremo | Tasa muy alta (50%) |
| 11 | `test_annuity_payment_many_periods` | Extremo | 360 períodos (hipoteca) |

### TestInternalRateOfReturn (5 tests)
| # | Test | Tipo | Descripción |
|---|------|------|-------------|
| 12 | `test_irr_normal_case` | Normal | Flujos de caja típicos |
| 13 | `test_irr_break_even` | Especial | Punto de equilibrio (TIR ≈ 0) |
| 14 | `test_irr_high_return` | Extremo | Retorno muy alto |
| 15 | `test_irr_single_return` | Normal | Un solo flujo de retorno |
| 16 | `test_irr_zero_derivative` | Extremo | Derivada cero (break) |

## 🚀 Cómo Ejecutar las Pruebas

### Requisitos
```bash
pip install pytest pytest-cov coverage
```

### Ejecutar tests
```bash
pytest test_finance.py -v
```

### Ejecutar tests con cobertura
```bash
pytest --cov=finance --cov-report=term-missing test_finance.py
```

### Generar reporte HTML de cobertura
```bash
pytest --cov=finance --cov-report=html test_finance.py
```

## 📁 Estructura del Proyecto

```
HW - Testing con Copilot/
├── finance.py          # Módulo con funciones financieras
├── test_finance.py     # Archivo de pruebas unitarias
├── requirements.txt    # Dependencias del proyecto
└── README.md          # Este archivo
```

## 🛠️ Herramientas Utilizadas

- **Python 3.12.6**
- **pytest 9.0.1** - Framework de testing
- **pytest-cov 7.0.0** - Plugin de cobertura para pytest
- **coverage 7.12.0** - Medición de cobertura de código
- **GitHub Copilot** - Asistencia en la generación de código y tests

## 📝 Conclusiones

- Se logró el **100% de cobertura** del código fuente
- Los 16 casos de prueba cubren escenarios normales, especiales y extremos
- El uso de GitHub Copilot aceleró significativamente el proceso de escritura de tests
- La organización en clases de test mejora la legibilidad y mantenibilidad del código
