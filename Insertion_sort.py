import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np
import time

class InsertionSortVisual:
    """
    Clase modular para implementar Insertion Sort con visualización
    """
    
    def __init__(self, datos):  # Corregido: __init__ en lugar de _init_
        self.datos_originales = datos.copy()
        self.datos = datos.copy()
        self.pasos = []
        self.tiempo_inicio = None
        self.tiempo_fin = None
        
        # Variables especiales del Insertion Sort
        self.key = None          # Elemento a insertar (pivote principal)
        self.j = None            # Índice de comparación (apuntador)
        self.i = None            # Índice del elemento actual
        self.comparaciones = 0   # Contador de comparaciones
        self.intercambios = 0    # Contador de intercambios
        
        # Variables para navegación
        self.paso_actual = 0
        self.fig = None
        self.ax = None
    
    def insertion_sort_visual(self):
        """
        Implementa Insertion Sort y guarda cada paso para visualización.
        
        Variables especiales del algoritmo:
        - key: Elemento a insertar (pivote principal)
        - j: Índice para comparar y mover elementos (apuntador)
        - i: Índice del elemento actual
        """
        n = len(self.datos)
        
        # Guardar estado inicial
        self._guardar_paso(0, 0, "Inicio")
        
        for i in range(1, n):
            self.i = i
            self.key = self.datos[i]  # ← PIVOTE PRINCIPAL: elemento a insertar
            self.j = i - 1            # ← APUNTADOR: índice para comparar
            
            # Guardar estado antes de comparar
            self._guardar_paso(i, self.j, f"Comparando key={self.key}")
            
            # Mover elementos mayores que key una posición adelante
            while self.j >= 0 and self.datos[self.j] > self.key:
                self.comparaciones += 1
                self.datos[self.j + 1] = self.datos[self.j]
                self.j -= 1
                self.intercambios += 1
                # Guardar estado después de cada movimiento
                self._guardar_paso(i, self.j, f"Desplazando {self.datos[self.j + 1]}")
            
            # Insertar key en su posición correcta
            self.datos[self.j + 1] = self.key
            self._guardar_paso(i, self.j + 1, f"Insertando key={self.key}")
        
        return self.pasos
    
    def _guardar_paso(self, actual_idx, clave_idx, descripcion):
        """
        Guarda un paso del algoritmo con información adicional
        """
        paso = {
            'datos': self.datos.copy(),
            'actual_idx': actual_idx,
            'clave_idx': clave_idx,
            'descripcion': descripcion,
            'key': self.key,
            'j': self.j,
            'i': self.i,
            'comparaciones': self.comparaciones,
            'intercambios': self.intercambios
        }
        self.pasos.append(paso)
    
    def visualizar_paso(self, paso, paso_num, total_pasos):
        """
        Visualiza un paso específico del algoritmo con gráfico de barras.
        
        Variables especiales destacadas:
        - actual_idx: Índice del elemento actual
        - clave_idx: Índice del elemento clave (key)
        - key: Valor del elemento a insertar
        """
        plt.clf()
        
        datos = paso['datos']
        actual_idx = paso['actual_idx']
        clave_idx = paso['clave_idx']
        key = paso['key']
        j = paso['j']
        i = paso['i']
        
        # Crear barras
        barras = plt.bar(range(len(datos)), datos)
        
        # Colorear las barras según su estado
        for idx, (barra, valor) in enumerate(zip(barras, datos)):
            if idx == actual_idx:
                barra.set_color('blue')      # Elemento actual
                barra.set_alpha(0.9)
            elif idx == clave_idx:
                barra.set_color('red')       # Elemento clave (key)
                barra.set_alpha(0.9)
            elif idx < actual_idx:
                barra.set_color('green')     # Ya ordenados
                barra.set_alpha(0.7)
            else:
                barra.set_color('gray')      # No procesados
                barra.set_alpha(0.4)
        
        # Configurar el gráfico
        plt.title(f'Insertion Sort - Paso {paso_num}/{total_pasos}\n'
                 f'Descripción: {paso["descripcion"]}\n'
                 f'Key: {key}, i: {i}, j: {j}, Comparaciones: {paso["comparaciones"]}, Intercambios: {paso["intercambios"]}')
        plt.xlabel('Índice')
        plt.ylabel('Valor')
        plt.ylim(0, max(datos) * 1.1)
        
        # Mostrar valores en las barras
        for idx, v in enumerate(datos):
            plt.text(idx, v + 0.5, str(v), ha='center', va='bottom', fontsize=8)
        
        # Agregar flechas para mostrar apuntadores
        if key is not None:
            plt.annotate(f'Key={key}', xy=(actual_idx, datos[actual_idx]), 
                        xytext=(actual_idx, datos[actual_idx] + 5),
                        arrowprops=dict(arrowstyle='->', color='red'))
        
        if j is not None and j >= 0:
            plt.annotate(f'j={j}', xy=(j, datos[j]), 
                        xytext=(j, datos[j] + 3),
                        arrowprops=dict(arrowstyle='->', color='blue'))
        
        plt.grid(True, alpha=0.3)
        plt.pause(1.5)
    
    def on_key_press(self, event):
        """
        Maneja los eventos de teclado para navegación
        """
        if event.key == 'left':
            self.paso_anterior()
        elif event.key == 'right':
            self.paso_siguiente()
        elif event.key == ' ':
            self.auto_play()
        elif event.key == 'r':
            self.reiniciar()
    
    def paso_anterior(self):
        """
        Va al paso anterior
        """
        if self.paso_actual > 0:
            self.paso_actual -= 1
            self.mostrar_paso_actual()
    
    def paso_siguiente(self):
        """
        Va al paso siguiente
        """
        if self.paso_actual < len(self.pasos) - 1:
            self.paso_actual += 1
            self.mostrar_paso_actual()
    
    def auto_play(self):
        """
        Reproduce automáticamente todos los pasos
        """
        for i in range(len(self.pasos)):
            self.paso_actual = i
            self.mostrar_paso_actual()
            plt.pause(1.0)
    
    def reiniciar(self):
        """
        Reinicia la visualización al primer paso
        """
        self.paso_actual = 0
        self.mostrar_paso_actual()
    
    def mostrar_paso_actual(self):
        """
        Muestra el paso actual con navegación
        """
        if self.paso_actual < len(self.pasos):
            paso = self.pasos[self.paso_actual]
            self.visualizar_paso(paso, self.paso_actual + 1, len(self.pasos))
    
    def ejecutar_visualizacion(self):
        """
        Ejecuta el algoritmo completo con visualización
        """
        print("INICIANDO INSERTION SORT")
        print(f"Datos originales: {self.datos_originales}")
        print("\n VARIABLES ESPECIALES DEL ALGORITMO:")
        print("   • key: Elemento a insertar (pivote principal)")
        print("   • j: Índice para comparar y mover elementos (apuntador)")
        print("   • i: Índice del elemento actual")
        print("   • comparaciones: Contador de comparaciones")
        print("   • intercambios: Contador de intercambios")
        # print("\n CONTROLES:")
        #print("   • Flecha ←: Paso anterior")
        #print("   • Flecha →: Paso siguiente")
        #print("   • Espacio: Auto-play")
        #print("   • R: Reiniciar")
        #print("="*60)
        
        # Medir tiempo
        self.tiempo_inicio = time.time()
        pasos = self.insertion_sort_visual()
        self.tiempo_fin = time.time()
        
        # Mostrar pasos en terminal
        print("\nPASOS DEL ALGORITMO:")
        for i, paso in enumerate(pasos):
            print(f"Paso {i+1}: {paso['datos']} | {paso['descripcion']}")
        
        # Configurar visualización con navegación
        self.fig, self.ax = plt.subplots(figsize=(14, 10))
        self.fig.canvas.mpl_connect('key_press_event', self.on_key_press)
        
        # Mostrar primer paso
        self.paso_actual = 0
        self.mostrar_paso_actual()
        
        # Mostrar estadísticas
        tiempo_total = self.tiempo_fin - self.tiempo_inicio
        print(f"\n ESTADÍSTICAS DEL INSERTION SORT")
        print(f"Total de pasos: {len(pasos)}")
        print(f"Tiempo total: {tiempo_total:.4f} segundos")
        print(f"Comparaciones realizadas: {self.comparaciones}")
        print(f"Intercambios realizados: {self.intercambios}")
        print(f"Complejidad: O(n²) - Peor caso")
        print("="*60)
        
        plt.show()

def main():
    """
    Función principal que ejecuta el algoritmo y la visualización.
    """
    # Datos de ejemplo
    datos = [64, 34, 25, 12, 22, 11, 90]
    
    # Crear instancia del algoritmo
    insertion_sort = InsertionSortVisual(datos)
    
    # Ejecutar visualización
    insertion_sort.ejecutar_visualizacion()

if __name__ == "__main__":  # Corregido: __name__ en lugar de _name_
    main()
