from collections import deque
from trie import Trie


class Homework(Trie):
    def __init__(self):
        super().__init__()
        # Зберігає всі слова для швидкого пошуку за суфіксом
        self.all_words = set()

    def put(self, key, value):
        """Додає слово в префиксне дерево и синхронизує набір слів."""
        if not isinstance(key, str) or not key:
            raise TypeError("Key має бути непорожнім рядком")
        super().put(key, value)
        self.all_words.add(key)

    def count_words_with_suffix(self, pattern: str) -> int:
        """
        Рахує кількість слів, що закінчуються заданим шаблоном.
        
        Args:
            pattern: Суфікс для пошуку
            
        Returns:
            Кількість слів з заданим суфіксом
        """
        # Перевірка вхідних даних
        if not isinstance(pattern, str):
            raise TypeError("Pattern має бути рядком")

        if not pattern:
            # Порожній суфікс - повертаємо кількість всіх слів
            return len(self.all_words)

        return sum(1 for word in self.all_words if word.endswith(pattern))

    def has_prefix(self, prefix: str) -> bool:
        """
        Перевіряє, чи існує хоча б одне слово з заданим префіксом.
        
        Args:
            prefix: Префікс для пошуку
            
        Returns:
            True, якщо існує слово з заданим префіксом, інакше False
        """
        # Перевірка вхідних даних
        if not isinstance(prefix, str):
            raise TypeError("Prefix має бути рядком")
        
        # Якщо дерево порожнє
        if self.root is None:
            return False

        # Особливий випадок: порожній префікс
        if not prefix:
            return len(self.all_words) > 0

        # Проходимо по дереву за символами префікса
        current = self.root
        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]

        # Перевіряємо, чи є слова з таким префіксом
        # Використовуємо BFS для пошуку кінцевих вузлів
        queue = deque([current])
        while queue:
            node = queue.popleft()
            
            # Якщо це кінцевий вузол
            if node.value is not None:
                return True
            
            queue.extend(node.children.values())

        return False

    def delete(self, key):
        """Видаляє слово із дерева та із множени all_words."""
        if not isinstance(key, str):
            raise TypeError("Key має бути рядком")
        super().delete(key)
        self.all_words.discard(key)

if __name__ == "__main__":
    # Тестування
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    print(f"Слова на 'e': {trie.count_words_with_suffix('e')}")  # 1
    print(f"Слова на 'ion': {trie.count_words_with_suffix('ion')}")  # 1
    print(f"Слова на 'a': {trie.count_words_with_suffix('a')}")  # 1
    print(f"Слова на 'at': {trie.count_words_with_suffix('at')}")  # 1
    
    # Перевірка порожнього суфікса
    print(f"Всього слів: {trie.count_words_with_suffix('')}")  # 4
    
    # Перевірка наявності префікса
    print(f"Є префікс 'app': {trie.has_prefix('app')}")  # True
    print(f"Є префікс 'bat': {trie.has_prefix('bat')}")  # False
    print(f"Є префікс 'ban': {trie.has_prefix('ban')}")  # True
    print(f"Є префікс 'ca': {trie.has_prefix('ca')}")  # True
    
    # Перевірка порожнього префікса
    print(f"Є порожній префікс: {trie.has_prefix('')}")  # True
    
    # Тестування з великою кількістю даних
    big_trie = Homework()
    for i in range(10000):
        big_trie.put(f"word{i}", i)
    
    print(f"\nТест з великими даними:")
    print(f"Слова на '0': {big_trie.count_words_with_suffix('0')}")
    print(f"Є префікс 'word999': {big_trie.has_prefix('word999')}")
    
    # Тестування обробки помилок
    try:
        trie.count_words_with_suffix(123)
    except TypeError as e:
        print(f"\nОбробка помилки в count_words_with_suffix: {e}")
    
    try:
        trie.has_prefix(123)
    except TypeError as e:
        print(f"Обробка помилки в has_prefix: {e}")