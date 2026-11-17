# Importando nodo
from S02T0201_linked_list import Node

# Creando la clase de una lista enlazada

class SinglyLinkList:
    # constructor 
    def __init__ (self):
        self.head = None
    # metodo de inserción de nodo en la lista 
    def append(self, data):
        # Creo el nodo cada q se insertA un dato
        new_node = Node(data)
        # si la lista esta vacia apuntamos el head al nuevo nodo q se creo 
        if not self.head: 
            self.head = new_node
            return
        # si la lista no esta vacia hay q recorrer el nodo
        # hasta el final de la lista 
        #estableciendo el nodo actual 
        # como el primero de la lista 
        current_node = self.head  #nodo actual

        while current_node.next:
            current_node = current_node.next
        
        current_node.next = new_node
        

# 1 Creo funcion principal
def main():
    # creando una instancia de una lista enlazada
    my_list = SinglyLinkList()
    # agregar elemntos a la lista 
    my_list.append(30)
    my_list.append(59)
    my_list.append(80)
    my_list.append(100)
    # recorrer la lista 
    for value in my_list.head.iter():
        print(f"{value},", end="")


# Evaluo el valor de __name__
if __name__ == "__main__":
    main()