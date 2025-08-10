"""
Interfaces que definen los contratos para revisores y generadores de reportes.
Garantiza que todas las implementaciones sigan el mismo estándar.

@author Tu Nombre
@version 1.0
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any


class IRevisarCalidad(ABC):
    """
    Interface que define el contrato para todos los revisores de calidad.
    Cualquier clase que implemente esta interface DEBE cumplir estos métodos.
    Esto OBLIGA a seguir un estándar uniforme para verificar calidad.
    """
    
    @abstractmethod
    def pasa_calidad(self, ruta_archivo: str) -> bool:
        """
        Método principal: determina si un archivo cumple con los estándares
        @param ruta_archivo: Ruta del archivo a revisar
        @return: True si pasa la calidad, False si no
        """
        pass
    
    @abstractmethod
    def obtener_puntaje(self, ruta_archivo: str) -> float:
        """
        Calcula un puntaje de calidad del 0 al 100
        @param ruta_archivo: Ruta del archivo a analizar
        @return: Puntaje de 0.0 a 100.0 (100 = perfecto)
        """
        pass
    
    @abstractmethod
    def buscar_problemas(self, ruta_archivo: str) -> List[str]:
        """
        Busca y lista todos los problemas encontrados
        @param ruta_archivo: Ruta del archivo a revisar
        @return: Lista de strings describiendo cada problema
        """
        pass
    
    @abstractmethod
    def obtener_nombre_revisor(self) -> str:
        """
        Obtiene el nombre de este revisor (para reportes)
        @return: Nombre descriptivo del revisor
        """
        pass
    
    @abstractmethod
    def obtener_limites_configurados(self) -> Dict[str, float]:
        """
        Obtiene los límites/umbrales que usa este revisor
        @return: Diccionario con los límites configurados
        """
        pass
    
    @abstractmethod
    def configurar_limite(self, metrica: str, limite: float):
        """
        Configura un nuevo límite para una métrica específica
        @param metrica: Nombre de la métrica (ej: "complejidad_maxima")
        @param limite: Nuevo valor límite
        """
        pass
    
    @abstractmethod
    def puede_analizar(self, ruta_archivo: str) -> bool:
        """
        Verifica si este revisor puede analizar el archivo dado
        (por ejemplo, solo archivos .py)
        @param ruta_archivo: Ruta del archivo
        @return: True si puede analizarlo, False si no
        """
        pass
    
    @abstractmethod
    def obtener_estadisticas_detalladas(self) -> Dict[str, Any]:
        """
        Obtiene estadísticas detalladas del último análisis
        @return: Diccionario con métricas detalladas
        """
        pass


class IGenerarReporte(ABC):
    """
    Interface que define el contrato para generar reportes de calidad.
    Garantiza que todos los generadores de reportes tengan métodos uniformes.
    Esto OBLIGA a que cualquier reporte siga el mismo estándar.
    """
    
    @abstractmethod
    def crear_reporte(self, datos: Dict[str, Any]):
        """
        Crea un reporte basado en los datos proporcionados
        @param datos: Diccionario con toda la información a reportar
        """
        pass
    
    @abstractmethod
    def guardar_reporte(self, ruta_salida: str) -> bool:
        """
        Guarda el reporte en la ruta especificada
        @param ruta_salida: Donde guardar el archivo del reporte
        @return: True si se guardó exitosamente, False si hubo error
        """
        pass
    
    @abstractmethod
    def obtener_formato(self) -> str:
        """
        Obtiene el formato de este generador (HTML, PDF, etc.)
        @return: String con el formato (ej: "HTML", "PDF", "JSON")
        """
        pass
    
    @abstractmethod
    def obtener_extension(self) -> str:
        """
        Obtiene la extensión de archivo que usa este reporte
        @return: Extensión sin punto (ej: "html", "pdf", "json")
        """
        pass
    
    @abstractmethod
    def agregar_seccion(self, titulo: str, contenido: Any):
        """
        Añade una sección específica al reporte
        @param titulo: Título de la sección
        @param contenido: Contenido de la sección
        """
        pass
    
    @abstractmethod
    def agregar_errores(self, errores: List[str]):
        """
        Añade múltiples errores encontrados durante la validación
        @param errores: Lista de errores a incluir en el reporte
        """
        pass
    
    @abstractmethod
    def agregar_estadisticas(self, estadisticas: Dict[str, float]):
        """
        Añade estadísticas de calidad al reporte
        @param estadisticas: Diccionario con métricas y valores
        """
        pass
    
    @abstractmethod
    def configurar_metadatos(self, metadatos: Dict[str, str]):
        """
        Configura metadatos del reporte (autor, fecha, etc.)
        @param metadatos: Información adicional sobre el reporte
        """
        pass
    
    @abstractmethod
    def obtener_contenido(self) -> str:
        """
        Obtiene el contenido del reporte como string
        @return: Contenido completo del reporte
        """
        pass
    
    @abstractmethod
    def limpiar_reporte(self):
        """Limpia/resetea el reporte para empezar uno nuevo"""
        pass
    
    @abstractmethod
    def esta_listo(self) -> bool:
        """
        Verifica si el reporte está listo para ser guardado
        @return: True si tiene contenido suficiente, False si está vacío
        """
        pass