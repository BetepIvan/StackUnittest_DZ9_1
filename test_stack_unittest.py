import unittest
import sys
import os

# Добавляем путь к файлу Stack.py в системный путь
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Stack import Node, Stack


class TestNode(unittest.TestCase):
    """Тесты для класса Node"""

    def test_node_creation(self):
        """Тест создания узла без следующего узла"""
        node = Node(5)
        self.assertEqual(node.data, 5)
        self.assertIsNone(node.next_node)

    def test_node_with_next(self):
        """Тест создания узла со ссылкой на следующий узел"""
        next_node = Node(2)
        node = Node(1, next_node)
        self.assertEqual(node.data, 1)
        self.assertEqual(node.next_node.data, 2)
        self.assertEqual(node.next_node.next_node, None)


class TestStack(unittest.TestCase):
    """Тесты для класса Stack"""

    def setUp(self):
        """Подготовка тестового окружения"""
        self.stack = Stack(3)  # Стек размером 3 для тестов

    def test_stack_initialization(self):
        """Тест инициализации стека"""
        self.assertIsNone(self.stack.top)
        self.assertEqual(self.stack.stack_size, 3)

    def test_push_and_pop(self):
        """Тест добавления и удаления элементов"""
        self.stack.push(1)
        self.stack.push(2)
        self.assertEqual(self.stack.pop(), 2)
        self.assertEqual(self.stack.pop(), 1)

    def test_is_empty(self):
        """Тест проверки пустого стека"""
        self.assertTrue(self.stack.is_empty())
        self.stack.push(1)
        self.assertFalse(self.stack.is_empty())
        self.stack.pop()
        self.assertTrue(self.stack.is_empty())

    def test_is_full(self):
        """Тест проверки заполненного стека"""
        self.assertFalse(self.stack.is_full())
        self.stack.push(1)
        self.stack.push(2)
        self.assertFalse(self.stack.is_full())
        self.stack.push(3)
        self.assertTrue(self.stack.is_full())

    def test_stack_overflow(self):
        """Тест переполнения стека"""
        self.stack.push(1)
        self.stack.push(2)
        self.stack.push(3)
        result = self.stack.push(4)  # Попытка добавить четвертый элемент
        self.assertEqual(result, "Стэк переполнен")

    def test_stack_underflow(self):
        """Тест извлечения из пустого стека"""
        result = self.stack.pop()
        self.assertEqual(result, "Стэк пуст")

    def test_clear_stack(self):
        """Тест очистки стека"""
        self.stack.push(1)
        self.stack.push(2)
        self.assertFalse(self.stack.is_empty())
        self.stack.clear_stack()
        self.assertTrue(self.stack.is_empty())

    def test_get_data(self):
        """Тест получения данных по индексу"""
        self.stack.push(1)
        self.stack.push(2)
        self.stack.push(3)

        # Проверяем получение данных по индексу (0 - вершина)
        self.assertEqual(self.stack.get_data(0), 3)
        self.assertEqual(self.stack.get_data(1), 2)
        self.assertEqual(self.stack.get_data(2), 1)
        self.assertEqual(self.stack.get_data(3), "Out of range")  # Вне диапазона

    def test_size_stack(self):
        """Тест получения размера стека"""
        self.assertEqual(self.stack.size_stack(), 0)
        self.stack.push(1)
        self.assertEqual(self.stack.size_stack(), 1)
        self.stack.push(2)
        self.assertEqual(self.stack.size_stack(), 2)
        self.stack.pop()
        self.assertEqual(self.stack.size_stack(), 1)

    def test_counter_int(self):
        """Тест подсчета целых чисел в стеке"""
        self.assertEqual(self.stack.counter_int(), 0)

        self.stack.push(1)
        self.stack.push("text")
        self.stack.push(3)
        self.assertEqual(self.stack.counter_int(), 2)

        self.stack.push(2.5)  # float - не целое число
        self.assertEqual(self.stack.counter_int(), 2)

    def test_mixed_operations(self):
        """Тест смешанных операций со стеком"""
        # Добавляем элементы
        for i in range(3):
            self.stack.push(i)

        # Проверяем состояние
        self.assertTrue(self.stack.is_full())
        self.assertFalse(self.stack.is_empty())
        self.assertEqual(self.stack.size_stack(), 3)

        # Извлекаем элементы
        for i in range(2, -1, -1):
            self.assertEqual(self.stack.pop(), i)

        # Проверяем конечное состояние
        self.assertTrue(self.stack.is_empty())
        self.assertFalse(self.stack.is_full())
        self.assertEqual(self.stack.size_stack(), 0)


if __name__ == '__main__':
    # Запуск тестов с подробным выводом
    unittest.main(verbosity=2)