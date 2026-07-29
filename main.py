class PriorityQueue:
    
    def __init__(self):
        self.heap = []
        
    def insert(self, elem):
        """Adds an element to a queue"""
        self.heap.append(elem)
        
        self._bubble_up(len(self.heap) - 1)
        
    def peek(self):
        """Returns an max element from queue but does not remove it"""
        if not self.heap:
            raise IndexError("Empty queue")
            
        return self.heap[0]
        
    def extract_max(self):
        """Gives back max element and deletes from queue"""
        if not self.heap:
            raise IndexError("Empty queue")
        
        if len(self.heap) == 1:
            return self.heap.pop()
            
        max_val = self.heap[0]
        
        self.heap[0] = self.heap.pop()
        
        self._bubble_down(0)
        
        return max_val 
        
    def _bubble_up(self, index):
        """Moves element up until parent has higher priority"""
        parent_index = (index - 1) // 2
        
        while index > 0 and self.heap[index] > self.heap[parent_index]:
            self.heap[index], self.heap[parent_index] = self.heap[parent_index], self.heap[index]
            
            index = parent_index
            parent_index = (index - 1) // 2
            
    def _bubble_down(self, index):
        """Moves element down until parent has higher priority"""
        
        left_child = index * 2 + 1 
        right_child = index * 2 + 2
        largest_so_far = index 
        
        size = len(self.heap)
        
        while True:
            if left_child < size and self.heap[left_child] > self.heap[largest_so_far]:
                largest_so_far = left_child
                
            if right_child < size and self.heap[right_child] > self.heap[largest_so_far]:
                largest_so_far = right_child
                
            if largest == index:
                break
            
            self.heap[index], self.heap[largest_so_far] = slef.heap[largest_so_far], self.heap[index]
            index = largest_so_far
    
