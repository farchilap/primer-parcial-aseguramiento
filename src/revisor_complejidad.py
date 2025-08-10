"""
Implementación que revisa la complejidad ciclomática del código.
Si encuentra código muy complejo, lo RECHAZA automáticamente.

@author Tu Nombre
@version 1.0
"""

import random
import os
from typing import Dict, List, Any
from interfaces import IRevisarCalidad


class RevisorComplejidad(IRevisarCalidad):
    """Revisor de complejidad ciclomática"""
    
    def __init__(self):
        self.limites: Dict[str, float] = {
            "complejidad_maxima": 10.0,
            "metodos_maximos_por_clase": 15.0
        }
        self.estadisticas_ultimo_analisis: Dict[str, Any] = {}
    
    def pasa_calidad(self, ruta_archivo: str) -> bool:
        try:
            complejidad = self._calcular_complejidad(ruta_archivo)
            limite = self.limites["complejidad_maxima"]
            
            print(f"🔍 Analizando complejidad de: {ruta_archivo}")
            print(f"📊 Complejidad encontrada: {complejidad}")
            print(f"🎯 Límite máximo: {limite}")
            
            pasa = complejidad <= limite
            print("✅ APROBADO" if pasa else "❌ RECHAZADO - Muy complejo")
            
            return pasa
            
        except Exception as e:
            print(f"💥 Error al analizar: {str(e)}")
            return False
    
    def obtener_puntaje(self, ruta_archivo: str) -> float:
        try:
            complejidad = self._calcular_complejidad(ruta_archivo)
            limite = self.limites["complejidad_maxima"]
            
            # Fórmula: mientras menos complejo, mejor puntaje
            if complejidad <= limite:
                return max(100 - (complejidad * 5), 60)
            else:
                return max(50 - (complejidad * 2), 0)
                
        except Exception:
            return 0.0  # Error = puntaje cero
    
    def buscar_problemas(self, ruta_archivo: str) -> List[str]:
        problemas = []
        
        try:
            complejidad = self._calcular_complejidad(ruta_archivo)
            
            # Revisar complejidad general
            if complejidad > self.limites["complejidad_maxima"]:
                problemas.append(
                    f"🚨 Complejidad ciclomática muy alta: {complejidad} "
                    f"(máximo permitido: {self.limites['complejidad_maxima']})"
                )
            
            # Simular otros problemas
            if complejidad > 15:
                problemas.append("⚠️ Método muy largo detectado")
            
            if complejidad > 20:
                problemas.append("🔄 Anidación excesiva detectada")
                
        except Exception as e:
            problemas.append(f"💥 Error al analizar archivo: {str(e)}")
        
        return problemas
    
    def obtener_nombre_revisor(self) -> str:
        return "Revisor de Complejidad Ciclomática"
    
    def obtener_limites_configurados(self) -> Dict[str, float]:
        return self.limites.copy()
    
    def configurar_limite(self, metrica: str, limite: float):
        self.limites[metrica] = limite
        print(f"🔧 Configurado {metrica} = {limite}")
    
    def puede_analizar(self, ruta_archivo: str) -> bool:
        return ruta_archivo.endswith(('.py', '.js', '.java'))
    
    def obtener_estadisticas_detalladas(self) -> Dict[str, Any]:
        return self.estadisticas_ultimo_analisis.copy()
    
    def _calcular_complejidad(self, ruta_archivo: str) -> float:
        """
        Calcula la complejidad ciclomática básica
        En un proyecto real, analizarías el código real
        """
        # Simulación: generar complejidad basada en el nombre del archivo
        complejidad_base = 1
        
        # Si el archivo existe, simular análisis real
        if os.path.exists(ruta_archivo):
            try:
                with open(ruta_archivo, 'r', encoding='utf-8') as file:
                    contenido = file.read()
                    # Contar estructuras de control
                    palabras_clave = ['if', 'elif', 'for', 'while', 'try', 'except', 'and', 'or']
                    for palabra in palabras_clave:
                        complejidad_base += contenido.count(palabra)
            except:
                pass
        else:
            # Simulación para archivos que no existen
            random.seed(hash(ruta_archivo))  # Consistente para el mismo archivo
            complejidad_base = random.randint(3, 25)
        
        # Guardar estadísticas
        self.estadisticas_ultimo_analisis = {
            "complejidad_calculada": float(complejidad_base),
            "archivo_analizado": ruta_archivo,
            "existe_archivo": os.path.exists(ruta_archivo)
        }
        
        return float(complejidad_base)