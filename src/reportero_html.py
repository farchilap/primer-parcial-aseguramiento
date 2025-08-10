"""
Implementación que genera reportes HTML de calidad.
Crea reportes bonitos y legibles para humanos.

@author Tu Nombre
@version 1.0
"""

from typing import Dict, List, Any
from interfaces import IGenerarReporte


class ReporteroHTML(IGenerarReporte):
    """Generador de reportes en formato HTML"""
    
    def __init__(self):
        self.contenido_html = []
        self._iniciar_html()
    
    def crear_reporte(self, datos: Dict[str, Any]):
        self.contenido_html.append("<h2>📊 Reporte de Calidad</h2>")
        self.contenido_html.append("<table border='1' style='border-collapse:collapse; width:100%;'>")
        self.contenido_html.append("<tr style='background-color:#f0f0f0;'><th>Métrica</th><th>Valor</th></tr>")
        
        for clave, valor in datos.items():
            self.contenido_html.append(f"<tr><td>{clave}</td><td>{valor}</td></tr>")
        
        self.contenido_html.append("</table>")
        self._finalizar_html()
    
    def guardar_reporte(self, ruta_salida: str) -> bool:
        try:
            with open(ruta_salida, 'w', encoding='utf-8') as archivo:
                archivo.write(''.join(self.contenido_html))
            print(f"✅ Reporte HTML guardado en: {ruta_salida}")
            return True
        except Exception as e:
            print(f"❌ Error guardando reporte: {str(e)}")
            return False
    
    def obtener_formato(self) -> str:
        return "HTML"
    
    def obtener_extension(self) -> str:
        return "html"
    
    def agregar_seccion(self, titulo: str, contenido: Any):
        self.contenido_html.append(f"<h3>{titulo}</h3>")
        self.contenido_html.append(f"<p>{contenido}</p>")
    
    def agregar_errores(self, errores: List[str]):
        self.contenido_html.append("<h3>🚨 Errores Encontrados</h3>")
        self.contenido_html.append("<ul>")
        for error in errores:
            self.contenido_html.append(f"<li>{error}</li>")
        self.contenido_html.append("</ul>")
    
    def agregar_estadisticas(self, estadisticas: Dict[str, float]):
        self.contenido_html.append("<h3>📈 Estadísticas</h3>")
        self.contenido_html.append("<ul>")
        for metrica, valor in estadisticas.items():
            self.contenido_html.append(f"<li>{metrica}: {valor}</li>")
        self.contenido_html.append("</ul>")
    
    def configurar_metadatos(self, metadatos: Dict[str, str]):
        # Implementación simple - se puede expandir
        pass
    
    def obtener_contenido(self) -> str:
        return ''.join(self.contenido_html)
    
    def limpiar_reporte(self):
        self.contenido_html.clear()
        self._iniciar_html()
    
    def esta_listo(self) -> bool:
        return len(self.contenido_html) > 5
    
    def _iniciar_html(self):
        self.contenido_html.extend([
            "<!DOCTYPE html>",
            "<html><head>",
            "<title>Reporte de Calidad</title>",
            "<style>",
            "body { font-family: Arial, sans-serif; margin: 20px; }",
            "table { width: 100%; border-collapse: collapse; }",
            "th, td { padding: 8px; text-align: left; border: 1px solid #ddd; }",
            "th { background-color: #f2f2f2; }",
            "h1 { color: #333; }",
            "h2 { color: #666; }",
            "h3 { color: #888; }",
            "</style>",
            "</head><body>",
            "<h1>🛡️ Guardian de Calidad - Reporte</h1>"
        ])
    
    def _finalizar_html(self):
        self.contenido_html.extend([
            "</body></html>"
        ])