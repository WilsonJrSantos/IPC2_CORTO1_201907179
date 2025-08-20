# Caso 1: Historial de navegación usando Pila (LIFO - Last In, First Out)

class HistorialNavegacion:
    def __init__(self):
        self.historial = []
        self.pagina_actual = None
    
    def visitar_pagina(self, url):
        """Visita una nueva página y la agrega al historial"""
        if self.pagina_actual is not None:
            self.historial.append(self.pagina_actual)
        self.pagina_actual = url
        print(f"Visitando: {url}")
    
    def retroceder(self):
        """Retrocede a la página anterior"""
        if not self.historial:
            print("No hay páginas anteriores en el historial")
            return None
        
        pagina_anterior = self.historial.pop()
        print(f"Retrocediendo de '{self.pagina_actual}' a '{pagina_anterior}'")
        self.pagina_actual = pagina_anterior
        return pagina_anterior
    
    def pagina_actual_info(self):
        """Muestra la página actual"""
        if self.pagina_actual:
            print(f"Página actual: {self.pagina_actual}")
        else:
            print("No hay página actual")
    
    def mostrar_historial(self):
        """Muestra todo el historial"""
        print(f"Página actual: {self.pagina_actual}")
        print(f"Historial: {self.historial}")
        print(f"Páginas en historial: {len(self.historial)}")

# Ejemplo de uso
if __name__ == "__main__":
    navegador = HistorialNavegacion()
    
    print("=== Simulación de Navegación ===")
    navegador.visitar_pagina("https://google.com")
    navegador.visitar_pagina("https://stackoverflow.com")
    navegador.visitar_pagina("https://github.com")
    navegador.visitar_pagina("https://python.org")
    
    print("\n=== Estado actual ===")
    navegador.mostrar_historial()
    
    print("\n=== Retrocediendo ===")
    navegador.retroceder()
    navegador.retroceder()
    
    print("\n=== Estado después de retroceder ===")
    navegador.mostrar_historial()
    
    print("\n=== Intentando retroceder más ===")
    navegador.retroceder()
    navegador.retroceder()
    navegador.retroceder()  # Esto debería mostrar mensaje de error