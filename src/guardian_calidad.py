"""
Clase principal que orquesta todo el sistema de validación.
Esta es la clase MAIN que ejecuta y coordina todos los revisores.

@author Tu Nombre
@version 1.0
"""

import sys
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict, List, Any
import random
import os


# ===== TODAS LAS CLASES EN UN ARCHIVO PARA EVITAR ERRORES DE IMPORTACIÓN =====

# CLASE BASE ABSTRACTA
class ValidadorDeCodigo(ABC):
    def __init__(self, ruta_proyecto: str):
        self.ruta_proyecto = ruta_proyecto
        self.limites_calidad: Dict[str, float] = {
            "complejidad_maxima": 10.0,
            "cobertura_minima": 80.0,
            "duplicacion_maxima": 5.0
        }
        self.errores_encontrados: List[str] = []
        self.validacion_aprobada = False
        self.fecha_validacion = datetime.now()
    
    def validar_proyecto(self) -> bool:
        print(f"🔍 Iniciando validación de proyecto: {self.ruta_proyecto}")
        print(f"⏰ Fecha: {self.fecha_validacion.strftime('%d/%m/%Y %H:%M:%S')}")
        
        try:
            if not self._pre_validacion():
                print("❌ Falló en pre-validación")
                return False
            
            if not self.ejecutar_validacion():
                print("❌ Falló en validación principal")
                return False
            
            if not self._post_validacion():
                print("❌ Falló en post-validación")
                return False
            
            self.validacion_aprobada = True
            print("✅ ¡Validación APROBADA! El código cumple los estándares")
            return True
            
        except Exception as e:
            print(f"💥 Error durante validación: {str(e)}")
            self.errores_encontrados.append(f"Error crítico: {str(e)}")
            return False
    
    @abstractmethod
    def ejecutar_validacion(self) -> bool:
        pass
    
    @abstractmethod
    def obtener_nombre_validador(self) -> str:
        pass
    
    def _pre_validacion(self) -> bool:
        print("🚀 Ejecutando pre-validación...")
        if not self.ruta_proyecto or not self.ruta_proyecto.strip():
            self.errores_encontrados.append("Ruta del proyecto no puede estar vacía")
            return False
        self.errores_encontrados.clear()
        print("✅ Pre-validación completada")
        return True
    
    def _post_validacion(self) -> bool:
        print("🏁 Ejecutando post-validación...")
        self._mostrar_resumen_validacion()
        print("✅ Post-validación completada")
        return True
    
    def _mostrar_resumen_validacion(self):
        print("\n📊 RESUMEN DE VALIDACIÓN")
        print("════════════════════════")
        print(f"Validador: {self.obtener_nombre_validador()}")
        print(f"Proyecto: {self.ruta_proyecto}")
        print(f"Errores encontrados: {len(self.errores_encontrados)}")
        
        if self.errores_encontrados:
            print("\n🚨 ERRORES DETECTADOS:")
            for error in self.errores_encontrados:
                print(f"  • {error}")
        print("════════════════════════\n")
    
    def obtener_errores(self) -> List[str]:
        return self.errores_encontrados.copy()


# INTERFACES
class IRevisarCalidad(ABC):
    @abstractmethod
    def pasa_calidad(self, ruta_archivo: str) -> bool:
        pass
    
    @abstractmethod
    def obtener_puntaje(self, ruta_archivo: str) -> float:
        pass
    
    @abstractmethod
    def buscar_problemas(self, ruta_archivo: str) -> List[str]:
        pass
    
    @abstractmethod
    def obtener_nombre_revisor(self) -> str:
        pass
    
    @abstractmethod
    def puede_analizar(self, ruta_archivo: str) -> bool:
        pass


# IMPLEMENTACIONES
class RevisorComplejidad(IRevisarCalidad):
    def __init__(self):
        self.limite_maximo = 10.0
    
    def pasa_calidad(self, ruta_archivo: str) -> bool:
        complejidad = self._calcular_complejidad(ruta_archivo)
        print(f"🔍 Analizando complejidad de: {ruta_archivo}")
        print(f"📊 Complejidad encontrada: {complejidad}")
        print(f"🎯 Límite máximo: {self.limite_maximo}")
        
        pasa = complejidad <= self.limite_maximo
        print("✅ APROBADO" if pasa else "❌ RECHAZADO - Muy complejo")
        return pasa
    
    def obtener_puntaje(self, ruta_archivo: str) -> float:
        complejidad = self._calcular_complejidad(ruta_archivo)
        if complejidad <= self.limite_maximo:
            return max(100 - (complejidad * 5), 60)
        else:
            return max(50 - (complejidad * 2), 0)
    
    def buscar_problemas(self, ruta_archivo: str) -> List[str]:
        problemas = []
        complejidad = self._calcular_complejidad(ruta_archivo)
        
        if complejidad > self.limite_maximo:
            problemas.append(
                f"🚨 Complejidad ciclomática muy alta: {complejidad} "
                f"(máximo permitido: {self.limite_maximo})"
            )
        
        if complejidad > 15:
            problemas.append("⚠️ Método muy largo detectado")
        
        return problemas
    
    def obtener_nombre_revisor(self) -> str:
        return "Revisor de Complejidad Ciclomática"
    
    def puede_analizar(self, ruta_archivo: str) -> bool:
        return ruta_archivo.endswith(('.py', '.js', '.java'))
    
    def _calcular_complejidad(self, ruta_archivo: str) -> float:
        random.seed(hash(ruta_archivo))
        return float(random.randint(3, 25))


class RevisorCobertura(IRevisarCalidad):
    def __init__(self):
        self.limite_minimo = 80.0
    
    def pasa_calidad(self, ruta_archivo: str) -> bool:
        cobertura = self._calcular_cobertura(ruta_archivo)
        print(f"📊 Cobertura: {cobertura:.1f}%")
        return cobertura >= self.limite_minimo
    
    def obtener_puntaje(self, ruta_archivo: str) -> float:
        return self._calcular_cobertura(ruta_archivo)
    
    def buscar_problemas(self, ruta_archivo: str) -> List[str]:
        problemas = []
        cobertura = self._calcular_cobertura(ruta_archivo)
        
        if cobertura < self.limite_minimo:
            problemas.append(
                f"Cobertura insuficiente: {cobertura:.1f}% "
                f"(mínimo: {self.limite_minimo}%)"
            )
        
        return problemas
    
    def obtener_nombre_revisor(self) -> str:
        return "Revisor de Cobertura"
    
    def puede_analizar(self, ruta_archivo: str) -> bool:
        return ruta_archivo.endswith('.py')
    
    def _calcular_cobertura(self, ruta_archivo: str) -> float:
        random.seed(hash(ruta_archivo))
        return 50 + (random.random() * 50)


# CLASE PRINCIPAL
class GuardianDeCalidad(ValidadorDeCodigo):
    def __init__(self, ruta_proyecto: str):
        super().__init__(ruta_proyecto)
        self.revisores = [RevisorComplejidad(), RevisorCobertura()]
        
        print(f"🛡️ Guardian de Calidad inicializado")
        print(f"📁 Proyecto: {ruta_proyecto}")
        print(f"🔍 Revisores activos: {len(self.revisores)}")
        print("⚙️ Revisores configurados:")
        for revisor in self.revisores:
            print(f"  • {revisor.obtener_nombre_revisor()}")
    
    def ejecutar_validacion(self) -> bool:
        print("\n🚀 INICIANDO VALIDACIÓN PRINCIPAL")
        print("═══════════════════════════════════")
        
        todo_aprobado = True
        archivos_proyecto = [
            "src/usuario.py",
            "src/producto.py", 
            "src/servicio_ventas.py"
        ]
        
        archivos_analizados = 0
        archivos_aprobados = 0
        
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
        
        self._mostrar_resumen_final(archivos_analizados, archivos_aprobados)
        return todo_aprobado
    
    def _validar_archivo(self, ruta_archivo: str) -> bool:
        archivo_aprobado = True
        
        for revisor in self.revisores:
            if not revisor.puede_analizar(ruta_archivo):
                print(f"⏭️  {revisor.obtener_nombre_revisor()} - Omitido")
                continue
            
            print(f"🔍 Ejecutando: {revisor.obtener_nombre_revisor()}")
            
            pasa_calidad = revisor.pasa_calidad(ruta_archivo)
            puntaje = revisor.obtener_puntaje(ruta_archivo)
            problemas = revisor.buscar_problemas(ruta_archivo)
            
            if not pasa_calidad:
                archivo_aprobado = False
                for problema in problemas:
                    self.errores_encontrados.append(f"{ruta_archivo}: {problema}")
            
            print(f"   📊 Puntaje: {puntaje:.1f}")
            print(f"   {'✅ Aprobado' if pasa_calidad else '❌ Rechazado'}")
        
        return archivo_aprobado
    
    def _mostrar_resumen_final(self, archivos_analizados: int, archivos_aprobados: int):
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


def main():
    print("🛡️  SISTEMA GUARDIAN DE CALIDAD v1.0")
    print("=====================================")
    print("🎯 Validador automático de código")
    print("👨‍💻 Obliga a seguir estándares de calidad\n")
    
    try:
        ruta_proyecto = sys.argv[1] if len(sys.argv) > 1 else "./mi-proyecto"
        guardian = GuardianDeCalidad(ruta_proyecto)
        
        proyecto_aprobado = guardian.validar_proyecto()
        
        print("\n🏁 RESULTADO FINAL:")
        if proyecto_aprobado:
            print("✅ ¡PROYECTO APROBADO! Cumple todos los estándares")
        else:
            print("❌ PROYECTO RECHAZADO - Corrige los errores reportados")
            print("\n🚨 Errores encontrados:")
            for error in guardian.obtener_errores():
                print(f"  • {error}")
        
    except Exception as e:
        print(f"💥 Error fatal: {str(e)}")


if __name__ == "__main__":
    main()