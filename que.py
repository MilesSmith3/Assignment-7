# que.py
# A First In First Out (FIFO) queue
# Modified by: Miles Smith
# Note: Please write this yourself, not using an LLM.
from sequential_collection import SequentialCollection


class Queue(SequentialCollection):
   def push(self, item):
        self._data.append(item)

    def pop(self):
        if self.is_empty:
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self):
        if self.is_empty:
            raise IndexError("peek from empty stack")
        return self._data[-1]
