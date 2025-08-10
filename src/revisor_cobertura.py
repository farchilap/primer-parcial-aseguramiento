"""
Implementación que revisa la cobertura de código.
Si encuentra cobertura insuficiente, lo RECHAZA automáticamente.

@author Tu Nombre  
@version 1.0
"""

import random
from typing import Dict, List, Any
from interfaces import IRevisarCalidad


class RevisorCobertura(IRevisarCalidad):
    """Revisor de cobertura de código"""
    
    def __init__(self):
        self.limite_minimo = 80.0
        self.estadisticas: Dict[str, Any] = {}
    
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
        
        if cobertura < 50:
            problemas.append("🚨 Cobertura crítica - Faltan muchas pruebas")
        elif cobertura < 70:
            problemas.append("⚠️ Cobertura baja - Se necesitan más pruebas")
            
        return problemas
    
    def obtener_nombre_revisor(self) -> str:
        return "Revisor de Cobertura"
    
    def obtener_limites_configurados(self) -> Dict[str, float]:
        return {"cobertura_minima": self.limite_minimo}
    
    def configurar_limite(self, metrica: str, limite: float):
        if metrica == "cobertura_minima":
            self.limite_minimo = limite
            print(f"🔧 Configurada cobertura mínima: {limite}%")
    
    def puede_analizar(self, ruta_archivo: str) -> bool:
        return ruta_archivo.endswith('.py')
    
    def obtener_estadisticas_detalladas(self) -> Dict[str, Any]:
        return self.estadisticas.copy()
    
    def _calcular_cobertura(self, ruta_archivo: str) -> float:
        """
        Simula cálculo de cobertura - en la vida real conectarías con coverage.py
        """
        # Generar cobertura consistente basada en el archivo
        random.seed(hash(ruta_archivo))
        cobertura = 50 + (random.random() * 50)  # Entre 50-100%
        
        # Guardar estadísticas
        self.estadisticas = {
            "cobertura_calculada": cobertura,
            "archivo_analizado": ruta_archivo,
            "cumple_minimo": cobertura >= self.limite_minimo
        }
        
        return cobertura