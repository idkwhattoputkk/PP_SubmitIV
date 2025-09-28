#!/usr/bin/env python3
"""
Script para ejecutar los tres programas de Conway's Game of Life
y generar un informe de rendimiento comparativo.
"""

import subprocess
import sys
import time
import json
from datetime import datetime
import os
import multiprocessing

def run_program(program_name, script_path):
    """Ejecuta un programa y captura su salida."""
    print(f"\n{'='*60}")
    print(f"Ejecutando: {program_name}")
    print(f"{'='*60}")
    
    start_time = time.time()
    
    try:
        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True,
            timeout=300  # 5 minutos timeout
        )
        
        end_time = time.time()
        total_time = end_time - start_time
        
        if result.returncode == 0:
            print("✓ Ejecución exitosa")
            print(f"Tiempo total de ejecución: {total_time:.3f} s")
            return {
                'success': True,
                'stdout': result.stdout,
                'stderr': result.stderr,
                'total_time': total_time,
                'returncode': result.returncode
            }
        else:
            print("✗ Error en la ejecución")
            print(f"Código de salida: {result.returncode}")
            print(f"Error: {result.stderr}")
            return {
                'success': False,
                'stdout': result.stdout,
                'stderr': result.stderr,
                'total_time': total_time,
                'returncode': result.returncode
            }
            
    except subprocess.TimeoutExpired:
        print("✗ Timeout: El programa tardó más de 5 minutos")
        return {
            'success': False,
            'stdout': '',
            'stderr': 'Timeout after 5 minutes',
            'total_time': 300,
            'returncode': -1
        }
    except Exception as e:
        print(f"✗ Error inesperado: {e}")
        return {
            'success': False,
            'stdout': '',
            'stderr': str(e),
            'total_time': 0,
            'returncode': -1
        }

def parse_times(output):
    """Extrae los tiempos de ejecución del output del programa."""
    lines = output.strip().split('\n')
    times = []
    
    for line in lines:
        if 'Corrida' in line and 's' in line:
            try:
                # Extraer el tiempo de líneas como "Corrida 1: 1.234 s"
                time_str = line.split(':')[1].strip().replace('s', '').strip()
                times.append(float(time_str))
            except (IndexError, ValueError):
                continue
    
    # Buscar el promedio final
    avg_time = None
    for line in lines:
        if 'Promedio' in line and 's' in line:
            try:
                avg_str = line.split(':')[1].strip().replace('s', '').strip()
                avg_time = float(avg_str)
                break
            except (IndexError, ValueError):
                continue
    
    return times, avg_time

def generate_report(results):
    """Genera un informe detallado de los resultados."""
    report = []
    report.append("INFORME DE RENDIMIENTO - CONWAY'S GAME OF LIFE")
    report.append("=" * 60)
    report.append(f"Fecha de ejecución: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"Sistema: {os.uname().sysname} {os.uname().release}")
    report.append("")
    
    # Resumen ejecutivo
    report.append("RESUMEN EJECUTIVO")
    report.append("-" * 30)
    
    successful_programs = [name for name, data in results.items() if data['success']]
    failed_programs = [name for name, data in results.items() if not data['success']]
    
    report.append(f"Programas ejecutados exitosamente: {len(successful_programs)}/3")
    if successful_programs:
        report.append(f"Programas exitosos: {', '.join(successful_programs)}")
    if failed_programs:
        report.append(f"Programas con errores: {', '.join(failed_programs)}")
    report.append("")
    
    # Comparación de rendimiento
    if len(successful_programs) >= 2:
        report.append("COMPARACIÓN DE RENDIMIENTO")
        report.append("-" * 35)
        
        performance_data = []
        for name, data in results.items():
            if data['success']:
                times, avg_time = parse_times(data['stdout'])
                if avg_time:
                    performance_data.append((name, avg_time, data['total_time']))
        
        if performance_data:
            # Ordenar por tiempo promedio (menor es mejor)
            performance_data.sort(key=lambda x: x[1])
            
            report.append("Ranking por tiempo promedio (menor es mejor):")
            for i, (name, avg_time, total_time) in enumerate(performance_data, 1):
                report.append(f"{i}. {name}: {avg_time:.3f} s (tiempo total: {total_time:.3f} s)")
            
            # Calcular speedup
            if len(performance_data) >= 2:
                baseline_time = performance_data[0][1]  # El más rápido
                report.append("")
                report.append("Speedup relativo:")
                for name, avg_time, _ in performance_data:
                    speedup = baseline_time / avg_time
                    report.append(f"  {name}: {speedup:.2f}x")
        report.append("")
    
    # Detalles por programa
    report.append("DETALLES POR PROGRAMA")
    report.append("-" * 25)
    
    for name, data in results.items():
        report.append(f"\n{name.upper()}")
        report.append("-" * len(name))
        
        if data['success']:
            times, avg_time = parse_times(data['stdout'])
            report.append(f"Estado: ✓ Exitoso")
            report.append(f"Tiempo total de ejecución: {data['total_time']:.3f} s")
            
            if times:
                report.append(f"Tiempos individuales: {[f'{t:.3f}' for t in times]} s")
                report.append(f"Tiempo mínimo: {min(times):.3f} s")
                report.append(f"Tiempo máximo: {max(times):.3f} s")
            
            if avg_time:
                report.append(f"Tiempo promedio (sin min/max): {avg_time:.3f} s")
        else:
            report.append(f"Estado: ✗ Falló")
            report.append(f"Código de salida: {data['returncode']}")
            if data['stderr']:
                report.append(f"Error: {data['stderr']}")
    
    # Configuración del sistema
    report.append("\nCONFIGURACIÓN DEL SISTEMA")
    report.append("-" * 30)
    
    try:
        import multiprocessing
        cpu_count = multiprocessing.cpu_count()
        report.append(f"Núcleos de CPU: {cpu_count}")
        report.append(f"Hilos utilizados (multithreading/multiprocessing): {cpu_count * 2}")
    except:
        report.append("No se pudo determinar la configuración de CPU")
    
    report.append(f"Tamaño de la grilla: 750x750 ({750*750:,} celdas)")
    report.append(f"Iteraciones por programa: 5")
    
    return "\n".join(report)

def main():
    """Función principal que ejecuta todos los programas y genera el informe."""
    print("INICIANDO BENCHMARK DE CONWAY'S GAME OF LIFE")
    print("=" * 50)
    
    # Definir los programas a ejecutar
    programs = {
        'Secuencial': 'conway_secuencial.py',
        'Multithreading': 'conway_multithreading.py',
        'Multiprocessing': 'conway_multiprocessing.py'
    }
    
    # Verificar que los archivos existan
    missing_files = []
    for name, script in programs.items():
        if not os.path.exists(script):
            missing_files.append(script)
    
    if missing_files:
        print(f"Error: Los siguientes archivos no existen: {', '.join(missing_files)}")
        return 1
    
    # Ejecutar cada programa
    results = {}
    for name, script in programs.items():
        results[name] = run_program(name, script)
    
    # Generar y guardar el informe
    report = generate_report(results)
    
    # Guardar informe en archivo
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    report_filename = f"informe_conway_{timestamp}.txt"
    
    with open(report_filename, 'w', encoding='utf-8') as f:
        f.write(report)
    
    # Mostrar informe en consola
    print("\n" + "="*60)
    print("INFORME GENERADO")
    print("="*60)
    print(report)
    print("\n" + "="*60)
    print(f"Informe guardado en: {report_filename}")
    print("="*60)
    
    # Guardar también en formato JSON para análisis posterior
    json_filename = f"resultados_conway_{timestamp}.json"
    json_data = {
        'timestamp': datetime.now().isoformat(),
        'system_info': {
            'platform': os.uname().sysname,
            'release': os.uname().release,
            'cpu_count': multiprocessing.cpu_count()
        },
        'results': results
    }
    
    with open(json_filename, 'w', encoding='utf-8') as f:
        json.dump(json_data, f, indent=2, ensure_ascii=False)
    
    print(f"Datos detallados guardados en: {json_filename}")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
