# Importando nodo
from S02T0201_linked_list import Node

# Creando la clase de una lista enlazada

class SinglyLinkList:
    # constructor 
    def __init__ (self):
        self.head = None
        self.tail= None
        self.size = 0

    # Busqueda de datos en la lista
    def search (self, data):
        for value in self.head.iter():
            if value.lower() == data.lower():
                return value
        return None
    # metodo de inserción de nodo en la lista 
    def append(self, data):
        # Creo el nodo cada q se insertA un dato
        new_node = Node(data)

        # Si hay un tail, en nuevo nodo
        #pasa a ser el nuevo teil
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node
        #
        else:
            self.tail = new_node
            self.head = new_node
        # se incrementa size en 1
        self.size += 1

    # insertando en posición intermedia 
    def append_at_location (self,data, index):
        if index < 1 or index > self.size + 1:
            raise IndexError(f"Indice {index} fuera de rango")

        #crear un nuevo nodo
        new_node = Node(data)
        # insertar al inicio de la lista
        if index == 1:
            new_node = self.head
            self.head = new_node
            if self.tail == None:
                self.tail = new_node
            # aumenta en 1 el tamaño
            self.size += 1
        #creando variables de control 
        # para las secciones intermedias
        current = self.head
        prev = None
        position = 1

        #traversal (recorrido)
        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1
        #llegando a la posición
        # Estoy al final ?
        if current is None:
            prev.nex = new_node
            self.tail = new_node
            self.size +1
            return

        
        # Si llegamos a una posición 
        #intermedia

        new_node.next = current
        prev.next = new_node
        self.size += 1

    # Borrando el primer elemnto de la lista 
    def delete_first_node(self):
        # Esta la lista vacia 
        if self.head is None:
            print("lista vacia, ¡No se puede eliminar nodo!")
            return None
        deleted_data = self.head.data
        self.head = self.head.next
        # quedó la lista vacia ahora ?
        if self.head is None:
            self.tail = None
        # actualizando el propiedad size
        self.size -= 1
        # retornamos el dato del nodo q borramos 
        return deleted_data

    #borrando ultimo elemento de la lista
    def delete_last_node(self):
        # Si la lista esta vacia no se puede borrar 
        if self.head is None:
            print(" Lista vacaia, no se puede eliminar ultimo nodo")
            return None
        # si la lista solo tiene un elemento 
        if self.head.next is None:
            deleted_data = self.head.data
            self.head = None
            self.tail = None
            self.size -= 1
            return deleted_data
        # Cuando la lista tiene más de un nodo 
        current = self.head
        while current.next.next: # se detiene cuando llega al penultimo deto de la lista 
            current = current.next
        deleted_data = current.next.data
        current.next = None
        self.tail = current
        self.size -= 1
        return deleted_data
    # eliminando nodo por su valor
    def delete_by_value(self,value):
        # CASO 1: si la lista esta vacia, no se puede eliminar nada 
        if self.head is None:
            print("Lista vacia, no se puede borrar nada")
            return None
        #CASO 2: si el nodo a eliminar es el primero 
        if self.head.data == value:
            return self.delete_first_node() #invoca una función
        #CASO 3: el nodo a borrar esta enmedio de la lista
        # #nos posicionamos en el prijmer nodo  
        current = self.head
        #iteramos
        while current.next and current.next.data != value:
            current = current.next
        # si llegamos al final 
        if current.next is None:
            print(f"No se encontró el valor: {value} en la lista")
            return None
        # si se encontó el valor
        deleted_value = current.next.data
        current.next = current.next.next
        # si el nodo a eliminarse es el ultimo actualiza tail
        if current.next is None:
            self.tail= current
        self.size -= 1
        return deleted_value
        

    # funcion de impresión
    def print_list(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next

# 1 Creo funcion principal
def main():
    # creando una instancia de una lista enlazada
    my_list = SinglyLinkList()
    
    # agregar elemntos a la lista 
    # my_list.append("Strong bread flour")
    # my_list.append("Fresh baker's yeast")
    # my_list.append("sugar")
    # my_list.append("Eggs")
    # Borrando el primer nodo
    del_value = my_list.delete_by_value("Eggs") 
    if del_value is not None:
        print(f"👍 Se borró exitosamente el valor {del_value}")
    #imprimiendo lista
    else:
        print(f"😓 No se encontro el valor a borrar")
    print("____________")
    my_list.print_list()

    print("\n----Insertando dato intermedio---")

    my_list.append_at_location("salt", 2)

    my_list.print_list()

    # Probando la funcion de busqueda 
    data_to_search = ["salt", "pepper", "sugar"]
    for data in data_to_search:
        found_value = my_list.search(data)
        if found_value:
            print(f"✨ Se encontró en la lista: {found_value}")
        else:
            print(f"😡 Elemento no encontrado: {data}")


# Evaluo el valor de __name__
if __name__ == "__main__":
    main()