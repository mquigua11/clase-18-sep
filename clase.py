from Node import Node
class SinglyLinkedList:
      def __init__(self):
          self.head = None 
           self.tail = None 
           self._size = 0

        def prepend(self, data):
            new_node = Node(data)
            new_mode.next = self.head
            self.head = new_node

        def append_tail(self, data):
                node = Node(data)
                if self.tail is None: #lista vacia 
                    self.head = self.tail = node
                else:
                    self.tail.next = node
                    self.tail = node
                self._size += 1

         def __str__(self)
             values = []
             current = self.head 
             while current:
                   values.append(str(current.data))
                   current = current.next
                return "-> ".join(values) + " ->  None"
      

         def tranversa(self):
           current = self.head
           while current:
                print(current.data, end="--")
                current = current.next
           print ("None")

         def _node_at(self, index):
           if index < 0 or index >= self.size:
                raise IndexError ("Indice fuera de rango")
           cur = self
           


      




