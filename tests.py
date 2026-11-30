# tests.py
# Tests of Stack and Queue
# Please exercise them enough to
# show they work under different combinations
# of operations and different orders of those operations
# Modified by: Miles Smith
import unittest
from stack import Stack
from que import Queue


class TestStack(unittest.TestCase):
    def test_stack_with_ints(self):
        stack = Stack()
        self.assertTrue(stack.is_empty)
        self.assertEqual(len(stack), 0)
        stack.push(1)
        stack.push(2)
        stack.push(3)
        self.assertFalse(stack.is_empty)
        self.assertEqual(len(stack), 3)
        self.assertEqual(stack.peek(), 3)
        self.assertEqual(len(stack), 3)
        self.assertEqual(stack.pop(), 3)
        self.assertEqual(stack.pop(), 2)
        stack.push(4)
        self.assertEqual(stack.peek(), 4)
        self.assertEqual(stack.pop(), 4)
        self.assertEqual(stack.pop(), 1)
        self.assertTrue(stack.is_empty)
        self.assertRaises(IndexError, stack.pop)
        self.assertRaises(IndexError, stack.peek)

    def test_stack_with_strings(self):
        stack = Stack()
        stack.push("apple")
        stack.push("banana")
        self.assertEqual(stack.peek(), "banana")
        self.assertEqual(stack.pop(), "banana")
        stack.push("cherry")
        self.assertEqual(stack.pop(), "cherry")
        self.assertEqual(stack.pop(), "apple")
        self.assertTrue(stack.is_empty)
        self.assertRaises(IndexError, stack.pop)
        self.assertRaises(IndexError, stack.peek)


class TestQueue(unittest.TestCase):

    def test_queue_with_ints(self):
        queue = Queue()
        self.assertTrue(queue.is_empty)
        self.assertEqual(len(queue), 0)
        queue.push(1)
        queue.push(2)
        queue.push(3)
        self.assertFalse(queue.is_empty)
        self.assertEqual(len(queue), 3)
        self.assertEqual(queue.peek(), 1)
        self.assertEqual(len(queue), 3)
        self.assertEqual(queue.pop(), 1)
        self.assertEqual(queue.pop(), 2)
        queue.push(4)
        self.assertEqual(queue.peek(), 3)
        self.assertEqual(queue.pop(), 3)
        self.assertEqual(queue.pop(), 4)
        self.assertTrue(queue.is_empty)
        self.assertRaises(IndexError, queue.pop)
        self.assertRaises(IndexError, queue.peek)

    def test_queue_with_strings(self):
        queue = Queue()
        queue.push("apple")
        queue.push("banana")
        self.assertEqual(queue.peek(), "apple")
        self.assertEqual(queue.pop(), "apple")
        queue.push("cherry")
        self.assertEqual(queue.pop(), "banana")
        self.assertEqual(queue.pop(), "cherry")
        self.assertTrue(queue.is_empty)
        self.assertRaises(IndexError, queue.pop)
        self.assertRaises(IndexError, queue.peek)


if __name__ == '__main__':
    unittest.main()
