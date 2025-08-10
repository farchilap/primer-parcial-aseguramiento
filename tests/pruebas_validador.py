"""
Pruebas básicas del sistema de validación.
Verifica que todos los componentes funcionen correctamente.

@author Tu Nombre
@version 1.0
"""

import sys
import os

# Agregar la carpeta src al path para poder importar
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from revisor_complejidad import RevisorComplejidad
from revisor_cobertura import RevisorCobertura
from guardian_calidad import GuardianDeCalidad
from reportero_html import ReporteroHTML


def main():
    print("🧪 EJECUTANDO PRUEBAS BÁSICAS")
    print("==============================")
    
    prueba_revisor_complejidad()
    prueba_revisor_cobertura()
    prueba_reportero_html()
    prueba_guardian_completo()
    
    print("\n✅ Todas las pruebas completadas")


def prueba_revisor_complejidad():
    print("\n🔍 Probando RevisorComplejidad...")
    
    revisor = RevisorComplejidad()
    archivo_test = "test_file.py"
    
    # Probar métodos principales
    resultado = revisor.pasa_calidad(archivo_test)
    puntaje = revisor.obtener_puntaje(archivo_test)
    problemas = revisor.buscar_problemas(archivo_test)
    
    print(f"Resultado: {'✅ PASA' if resultado else '❌ FALLA'}")
    print(f"Puntaje: {puntaje:.1f}")
    print(f"Problemas encontrados: {len(problemas)}")
    
    # Mostrar estadísticas
    stats = revisor.obtener_estadisticas_detalladas()
    print(f"Complejidad calculada: {stats.get('complejidad_calculada', 'N/A')}")


def prueba_revisor_cobertura():
    print("\n📊 Probando RevisorCobertura...")
    
    revisor = RevisorCobertura()
    archivo_test = "test_file.py"
    
    # Probar métodos principales
    resultado = revisor.pasa_calidad(archivo_test)
    puntaje = revisor.obtener_puntaje(archivo_test)
    problemas = revisor.buscar_problemas(archivo_test)
    
    print(f"Resultado: {'✅ PASA' if resultado else '❌ FALLA'}")
    print(f"Puntaje: {puntaje:.1f}")
    print(f"Problemas encontrados: {len(problemas)}")
    
    # Probar configuración de límites
    revisor.configurar_limite("cobertura_minima", 70.0)
    limites = revisor.obtener_limites_configurados()
    print(f"Límites configurados: {limites}")


def prueba_reportero_html():
    print("\n📄 Probando ReporteroHTML...")
    
    reportero = ReporteroHTML()
    
    # Crear reporte de prueba
    datos_test = {
        "Proyecto": "Prueba",
        "Archivos": 3,
        "Aprobados": 2,
        "Porcentaje": "66.7%"
    }
    
    reportero.crear_reporte(datos_test)
    reportero.agregar_errores(["Error 1: Complejidad alta", "Error 2: Cobertura baja"])
    
    # Verificar que esté listo
    if reportero.esta_listo():
        print("✅ Reporte creado correctamente")
        
        # Intentar guardar
        if reportero.guardar_reporte("test-reporte.html"):
            print("✅ Reporte guardado exitosamente")
        else:
            print("❌ Error al guardar reporte")
    else:
        print("❌ Reporte no está listo")


def prueba_guardian_completo():
    print("\n🛡️ Probando Guardian completo...")
    
    guardian = GuardianDeCalidad("./test-project")
    
    # Verificar que se inicializó correctamente
    print(f"Validador: {guardian.obtener_nombre_validador()}")
    print(f"Proyecto: {guardian.obtener_ruta_proyecto()}")
    
    # Ejecutar validación completa
    aprobado = guardian.validar_proyecto()
    
    print(f"Validación completa: {'✅ APROBADO' if aprobado else '❌ RECHAZADO'}")
    
    # Mostrar errores si los hay
    errores = guardian.obtener_errores()
    if errores:
        print(f"Errores encontrados: {len(errores)}")
        for i, error in enumerate(errores[:3], 1):  # Mostrar solo los primeros 3
            print(f"  {i}. {error}")
        if len(errores) > 3:
            print(f"  ... y {len(errores) - 3} errores más")


def prueba_integracion_completa():
    """Prueba de integración que verifica todo el flujo"""
    print("\n🔄 Prueba de Integración Completa...")
    
    # Crear guardian
    guardian = GuardianDeCalidad("./proyecto-integracion")
    
    # Agregar revisor personalizado (si se implementa)
    # guardian.agregar_revisor(MiRevisorPersonalizado())
    
    # Configurar límites personalizados
    guardian.configurar_limite("complejidad_maxima", 8.0)
    
    # Ejecutar validación
    resultado = guardian.validar_proyecto()
    
    print(f"Integración completa: {'✅ EXITOSA' if resultado else '❌ FALLÓ'}")
    
    return resultado


if __name__ == "__main__":
    main()
    
    # Opcional: ejecutar prueba de integración
    print("\n" + "="*50)
    prueba_integracion_completa()