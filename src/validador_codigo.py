"""
Clase base abstracta que define el flujo obligatorio de validación de código.
Esta clase OBLIGA a seguir un proceso específico que no puede ser evitado.

@author Tu Nombre
@version 1.0
"""

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict, List, Any


class ValidadorDeCodigo(ABC):
    """Clase base abstracta para validadores de código"""
    
    def __init__(self, ruta_proyecto: str):
        self.ruta_proyecto = ruta_proyecto
        self.limites_calidad: Dict[str, float] = {}
        self.errores_encontrados: List[str] = []
        self.validacion_aprobada = False
        self.fecha_validacion = datetime.now()
        
        # Configurar límites por defecto
        self._configurar_limites_por_defecto()
    
    def validar_proyecto(self) -> bool:
        """
        MÉTODO PRINCIPAL - Template Method Pattern
        Este método NO puede ser sobrescrito
        OBLIGA a seguir el proceso completo de validación
        """
        print(f"🔍 Iniciando validación de proyecto: {self.ruta_proyecto}")
        print(f"⏰ Fecha: {self.fecha_validacion.strftime('%d/%m/%Y %H:%M:%S')}")
        
        try:
            # PASO 1: Pre-validación (obligatorio)
            if not self._pre_validacion():
                print("❌ Falló en pre-validación")
                return False
            
            # PASO 2: Validación principal (implementado por clases hijas)
            if not self.ejecutar_validacion():
                print("❌ Falló en validación principal")
                return False
            
            # PASO 3: Post-validación (obligatorio)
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
        """
        MÉTODO ABSTRACTO - Las clases hijas DEBEN implementarlo
        Aquí va la lógica específica de cada tipo de validador
        """
        pass
    
    @abstractmethod
    def obtener_nombre_validador(self) -> str:
        """MÉTODO ABSTRACTO - Identifica el tipo de validador"""
        pass
    
    def _pre_validacion(self) -> bool:
        """Pre-validación: verifica que todo esté listo antes de validar"""
        print("🚀 Ejecutando pre-validación...")
        
        # Verificar que existe la ruta del proyecto
        if not self.ruta_proyecto or not self.ruta_proyecto.strip():
            self.errores_encontrados.append("Ruta del proyecto no puede estar vacía")
            return False
        
        # Limpiar errores previos
        self.errores_encontrados.clear()
        
        # Verificar configuración
        if not self.limites_calidad:
            print("⚠️ Advertencia: No hay límites de calidad configurados")
        
        print("✅ Pre-validación completada")
        return True
    
    def _post_validacion(self) -> bool:
        """Post-validación: acciones finales después de validar"""
        print("🏁 Ejecutando post-validación...")
        
        # Generar resumen
        self._mostrar_resumen_validacion()
        
        # Si hay errores críticos, fallar
        if self._tiene_errores_criticos():
            print("🚨 Validación RECHAZADA por errores críticos")
            return False
        
        print("✅ Post-validación completada")
        return True
    
    def _configurar_limites_por_defecto(self):
        """Configura los límites de calidad por defecto"""
        self.limites_calidad = {
            "complejidad_maxima": 10.0,
            "cobertura_minima": 80.0,
            "duplicacion_maxima": 5.0
        }
    
    def _tiene_errores_criticos(self) -> bool:
        """Verifica si hay errores que impiden continuar"""
        return any("crítico" in error.lower() for error in self.errores_encontrados)
    
    def _mostrar_resumen_validacion(self):
        """Muestra un resumen de la validación"""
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
    
    # MÉTODOS PÚBLICOS PARA ACCEDER A LA INFORMACIÓN
    
    def esta_aprobado(self) -> bool:
        return self.validacion_aprobada
    
    def obtener_errores(self) -> List[str]:
        return self.errores_encontrados.copy()
    
    def obtener_ruta_proyecto(self) -> str:
        return self.ruta_proyecto
    
    def obtener_limites(self) -> Dict[str, float]:
        return self.limites_calidad.copy()
    
    def configurar_limite(self, metrica: str, valor: float):
        self.limites_calidad[metrica] = valor
        print(f"📝 Configurado límite: {metrica} = {valor}")
    
    def obtener_fecha_validacion(self) -> datetime:
        return self.fecha_validacion