# Importar el elemento nodo
from s02t0201_linked_list import Node

# Empezar la definicion de Stack
class Stack:
    # Constructor
    def __init__(self):
        self.top = None
        self.size = 0
        pass

    # Verifica si esta vacia
    # Si el stack esta vacio debe retonar
    # verdadero
    def is_empty(self):
        return self.size == 0

    # Metodo push
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    # Metodo pop
    def pop(self):
        # Si esta vacio
        if self.is_empty():
            return None
        # Tomo  la referencia del top
        popped_value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_value

    # Peek()
    # La oprecion peek nos permite
    # inspeccionar el elemento del top
    # Sin retirarlo
    def peek(self):
        if self.isempty():
            return None
        return self.top.data
    
    # Borrar pila
    def clear(self):
        self.top = None
        self.size = 0
        
    # Retona el tamaño de la pila
    def get_size(self):
        return self.size
    
    def print_stack(self):
        # Imprima el stack
        current = self.top
        stack_values = []
        while current:
            stack_values.append(current.data)
            current = current.next
        print(stack_values)

# Creando una funcion principal
def main():
    # Creo el stack
    book_stack = Stack()
    # Agregar
    book_stack.push("* Investor Coach")
    book_stack.push("* Vivir de las Fibras")
    book_stack.push("* Pequeño Cerdo Capitalista")
    book_stack.push("* Money Coach")
    book_stack.push("* Padre Rico, Padre Pobre")

    # Orden para leer los libros
    print("Para volverte un maestro")
    print("de las finanzas personales")
    print("debes leer los libros en el siguiente orden: ")
    print("")
    while not book_stack.is_empty():
        print(book_stack.pop())

# 
if __name__ == "__main__":
    main()