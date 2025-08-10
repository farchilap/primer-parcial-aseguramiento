"""
Clase principal que orquesta todo el sistema de validación.
Esta es la clase MAIN que ejecuta y coordina todos los revisores.

@author Tu Nombre
@version 1.0
"""

import sys
from typing import List
from validador_codigo import ValidadorDeCodigo
from revisor_complejidad import RevisorComplejidad
from revisor_complejidad import RevisorCobertura


class GuardianDeCalidad(ValidadorDeCodigo):
    """Guardian principal que coordina toda la validación"""
    
    def __init__(self, ruta_proyecto: str):
        super().__init__(ruta_proyecto)
        self.revisores: List = []
        self._configurar_revisores()
        
        print(f"🛡️ Guardian de Calidad inicializado")
        print(f"📁 Proyecto: {ruta_proyecto}")
        print(f"🔍 Revisores activos: {len(self.revisores)}")
    
    def ejecutar_validacion(self) -> bool:
        """
        IMPLEMENTACIÓN OBLIGATORIA del método abstracto
        Aquí es donde se ejecuta toda la magia de validación
        """
        print("\n🚀 INICIANDO VALIDACIÓN PRINCIPAL")
        print("═══════════════════════════════════")
        
        todo_aprobado = True
        archivos_analizados = 0
        archivos_aprobados = 0
        
        try:
            # Simular archivos del proyecto
            archivos_proyecto = [
                "src/usuario.py",
                "src/producto.py", 
                "src/servicio_ventas.py"
            ]
            
            # Revisar cada archivo con todos los revisores
            for archivo in archivos_proyecto:
                print(f"\n📄 Analizando: {archivo}")
                archivo_aprobado = self._validar_archivo(archivo)
                
                archivos_analizados += 1
                if archivo_aprobado:
                    archivos_aprobados += 1
                    print(f"✅ {archivo} - APROBADO")
                else:
                    print(f"❌ {archivo} - RECHAZADO")
                    todo_aprobado = False
            
            # Mostrar resumen final
            self._mostrar_resumen_final(archivos_analizados, archivos_aprobados)
            
            return todo_aprobado
            
        except Exception as e:
            print(f"💥 Error durante validación: {str(e)}")
            self.errores_encontrados.append(f"Error crítico en validación: {str(e)}")
            return False
    
    def _validar_archivo(self, ruta_archivo: str) -> bool:
        """Valida un archivo específico usando todos los revisores"""
        archivo_aprobado = True
        
        for revisor in self.revisores:
            # Verificar si este revisor puede analizar el archivo
            if not revisor.puede_analizar(ruta_archivo):
                print(f"⏭️  {revisor.obtener_nombre_revisor()} - Omitido")
                continue
            
            print(f"🔍 Ejecutando: {revisor.obtener_nombre_revisor()}")
            
            # Revisar calidad
            pasa_calidad = revisor.pasa_calidad(ruta_archivo)
            puntaje = revisor.obtener_puntaje(ruta_archivo)
            problemas = revisor.buscar_problemas(ruta_archivo)
            
            # Si algún revisor rechaza, el archivo falla
            if not pasa_calidad:
                archivo_aprobado = False
                # Agregar problemas a la lista general
                for problema in problemas:
                    self.errores_encontrados.append(f"{ruta_archivo}: {problema}")
            
            print(f"   📊 Puntaje: {puntaje:.1f}")
            print(f"   {'✅ Aprobado' if pasa_calidad else '❌ Rechazado'}")
        
        return archivo_aprobado
    
    def _configurar_revisores(self):
        """Configura automáticamente todos los revisores disponibles"""
        # Agregar revisor de complejidad
        self.revisores.append(RevisorComplejidad())
        
        # Agregar revisor de cobertura
        self.revisores.append(RevisorCobertura())
        
        print("⚙️ Revisores configurados:")
        for revisor in self.revisores:
            print(f"  • {revisor.obtener_nombre_revisor()}")
    
    def _mostrar_resumen_final(self, archivos_analizados: int, archivos_aprobados: int):
        """Muestra un resumen final colorido y profesional"""
        print("\n🎯 RESUMEN FINAL DE VALIDACIÓN")
        print("══════════════════════════════════")
        
        porcentaje = (archivos_aprobados * 100.0) / archivos_analizados if archivos_analizados > 0 else 0
        
        print(f"📊 Archivos analizados: {archivos_analizados}")
        print(f"✅ Archivos aprobados: {archivos_aprobados}")
        print(f"❌ Archivos rechazados: {archivos_analizados - archivos_aprobados}")
        print(f"📈 Porcentaje de aprobación: {porcentaje:.1f}%")
        
        if porcentaje >= 80:
            print("🏆 ¡EXCELENTE! El proyecto cumple los estándares")
        elif porcentaje >= 60:
            print("⚠️ REGULAR - Necesita mejoras")
        else:
            print("🚨 CRÍTICO - Requiere refactorización urgente")
        
        print("══════════════════════════════════\n")
    
    def obtener_nombre_validador(self) -> str:
        return "Guardian de Calidad - Validador Principal"
    
    def agregar_revisor(self, revisor):
        """Método público para agregar revisores personalizados"""
        self.revisores.append(revisor)
        print(f"➕ Revisor agregado: {revisor.obtener_nombre_revisor()}")


def main():
    """Punto de entrada del programa"""
    print("🛡️  SISTEMA GUARDIAN DE CALIDAD v1.0")
    print("=====================================")
    print("🎯 Validador automático de código")
    print("👨‍💻 Obliga a seguir estándares de calidad\n")
    
    try:
        # Crear el guardian con la ruta del proyecto
        ruta_proyecto = sys.argv[1] if len(sys.argv) > 1 else "./mi-proyecto"
        guardian = GuardianDeCalidad(ruta_proyecto)
        
        # Ejecutar validación completa
        proyecto_aprobado = guardian.validar_proyecto()
        
        # Resultado final
        print("\n🏁 RESULTADO FINAL:")
        if proyecto_aprobado:
            print("✅ ¡PROYECTO APROBADO! Cumple todos los estándares")
            sys.exit(0)  # Éxito
        else:
            print("❌ PROYECTO RECHAZADO - Corrige los errores reportados")
            print("\n🚨 Errores encontrados:")
            for error in guardian.obtener_errores():
                print(f"  • {error}")
            sys.exit(1)  # Error
            
    except Exception as e:
        print(f"💥 Error fatal: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()


    