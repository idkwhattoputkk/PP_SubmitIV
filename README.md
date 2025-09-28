# Conway's Game of Life - Benchmark Suite

Este proyecto contiene tres implementaciones diferentes del Juego de la Vida de Conway para comparar el rendimiento entre enfoques secuenciales, multithreading y multiprocessing.

## Archivos

- `conway_secuencial.py` - Implementación secuencial (un solo hilo)
- `conway_multithreading.py` - Implementación con multithreading
- `conway_multiprocessing.py` - Implementación con multiprocessing
- `run_benchmark.py` - Script principal para ejecutar todos los programas y generar informes

## Uso

Para ejecutar el benchmark completo:

```bash
python3 run_benchmark.py
```

El script ejecutará automáticamente los tres programas en secuencia y generará:

1. **Informe de texto** (`informe_conway_YYYYMMDD_HHMMSS.txt`) - Reporte detallado con comparación de rendimiento
2. **Datos JSON** (`resultados_conway_YYYYMMDD_HHMMSS.json`) - Datos estructurados para análisis posterior

## Resultados Esperados

Basado en las pruebas realizadas, el orden de rendimiento típico es:

1. **Multiprocessing** - Más rápido debido al paralelismo real
2. **Secuencial** - Rendimiento base sin overhead de paralelización
3. **Multithreading** - Puede ser más lento debido al GIL de Python

## Configuración

- Grilla: 750x750 celdas (562,500 celdas total)
- Iteraciones por programa: 5
- Hilos/procesos: 2 × núcleos de CPU disponibles
- Sistema probado: macOS con 8 núcleos de CPU

## Requisitos

- Python 3.6+
- NumPy
- Multiprocessing (incluido en Python estándar)
# PP_SubmitIV
