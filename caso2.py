# Caso 2: Fila de impresión usando Cola (FIFO - First In, First Out)

from collections import deque
import time

class FilaImpresion:
    def __init__(self, nombre_impresora="Impresora-01"):
        self.cola = deque()
        self.nombre_impresora = nombre_impresora
        self.imprimiendo = False
        self.documento_actual = None
    
    def agregar_documento(self, nombre_documento, paginas=1, usuario="Usuario"):
        """Agrega un documento a la fila de impresión"""
        documento = {
            'nombre': nombre_documento,
            'paginas': paginas,
            'usuario': usuario,
            'timestamp': time.strftime("%H:%M:%S")
        }
        self.cola.append(documento)
        print(f"Documento '{nombre_documento}' agregado a la fila de impresión")
        print(f"Posición en la fila: {len(self.cola)}")
    
    def imprimir_siguiente(self):
        """Imprime el siguiente documento en la fila"""
        if not self.cola:
            print("No hay documentos en la fila de impresión")
            return None
        
        if self.imprimiendo:
            print(f"La impresora está ocupada imprimiendo: {self.documento_actual['nombre']}")
            return None
        
        self.documento_actual = self.cola.popleft()
        self.imprimiendo = True
        
        print(f"\n--- IMPRIMIENDO ---")
        print(f"Documento: {self.documento_actual['nombre']}")
        print(f"Usuario: {self.documento_actual['usuario']}")
        print(f"Páginas: {self.documento_actual['paginas']}")
        print(f"Hora de envío: {self.documento_actual['timestamp']}")
        
        # Simular tiempo de impresión
        tiempo_impresion = self.documento_actual['paginas'] * 2  # 2 segundos por página
        print(f"Tiempo estimado: {tiempo_impresion} segundos")
        
        return self.documento_actual
    
    def finalizar_impresion(self):
        """Finaliza la impresión actual"""
        if not self.imprimiendo:
            print("No hay impresión en curso")
            return
        
        print(f"Impresión completada: {self.documento_actual['nombre']}")
        self.imprimiendo = False
        self.documento_actual = None
        
        if self.cola:
            print(f"Siguiente en la fila: {self.cola[0]['nombre']}")
    
    def mostrar_fila(self):
        """Muestra el estado actual de la fila"""
        print(f"\n=== Estado de {self.nombre_impresora} ===")
        
        if self.imprimiendo:
            print(f"IMPRIMIENDO: {self.documento_actual['nombre']}")
        else:
            print("ESTADO: Libre")
        
        print(f"Documentos en fila: {len(self.cola)}")
        
        if self.cola:
            print("\nFila de impresión:")
            for i, doc in enumerate(self.cola, 1):
                print(f"  {i}. {doc['nombre']} ({doc['paginas']} págs.) - {doc['usuario']} [{doc['timestamp']}]")
        else:
            print("La fila está vacía")
    
    def cancelar_documento(self, nombre_documento):
        """Cancela un documento específico de la fila"""
        for i, doc in enumerate(self.cola):
            if doc['nombre'] == nombre_documento:
                documento_cancelado = list(self.cola)[i]
                # Convertir a lista, remover y convertir de vuelta
                cola_temp = list(self.cola)
                cola_temp.pop(i)
                self.cola = deque(cola_temp)
                print(f"Documento cancelado: {nombre_documento}")
                return documento_cancelado
        
        print(f"Documento '{nombre_documento}' no encontrado en la fila")
        return None

# Ejemplo de uso
if __name__ == "__main__":
    impresora = FilaImpresion("HP-LaserJet-Pro")
    
    print("=== Agregando documentos a la fila ===")
    impresora.agregar_documento("Informe_Mensual.pdf", 15, "Juan Pérez")
    impresora.agregar_documento("Presentación.pptx", 8, "María González")
    impresora.agregar_documento("Contrato.docx", 3, "Carlos López")
    impresora.agregar_documento("Manual_Usuario.pdf", 25, "Ana Martínez")
    
    print("\n=== Estado inicial ===")
    impresora.mostrar_fila()
    
    print("\n=== Procesando impresiones ===")
    impresora.imprimir_siguiente()
    impresora.mostrar_fila()
    
    print("\n=== Finalizando primera impresión ===")
    impresora.finalizar_impresion()
    
    print("\n=== Cancelando un documento ===")
    impresora.cancelar_documento("Contrato.docx")
    impresora.mostrar_fila()
    
    print("\n=== Procesando siguiente impresión ===")
    impresora.imprimir_siguiente()
    impresora.finalizar_impresion()
    
    print("\n=== Estado final ===")
    impresora.mostrar_fila()