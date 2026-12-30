import time
import unittest
from task2 import Homework


class TestHomeworkTrie(unittest.TestCase):
    def setUp(self):
        self.trie = Homework()
        self.words = ["apple", "application", "banana", "cat", "App", "apply"]
        for idx, word in enumerate(self.words):
            self.trie.put(word, idx)

    def test_count_words_with_suffix_basic_and_case_sensitive(self):
        self.assertEqual(self.trie.count_words_with_suffix("e"), 1)      # apple
        self.assertEqual(self.trie.count_words_with_suffix("ion"), 1)    # application
        self.assertEqual(self.trie.count_words_with_suffix("a"), 1)      # banana
        self.assertEqual(self.trie.count_words_with_suffix("at"), 1)     # cat
        self.assertEqual(self.trie.count_words_with_suffix("E"), 0)      # учёт регистра
        self.assertEqual(self.trie.count_words_with_suffix("xyz"), 0)    # совпадений нет

    def test_count_words_with_suffix_empty_and_empty_trie(self):
        self.assertEqual(self.trie.count_words_with_suffix(""), len(self.words))

        empty_trie = Homework()
        self.assertEqual(empty_trie.count_words_with_suffix("a"), 0)
        self.assertEqual(empty_trie.count_words_with_suffix(""), 0)

    def test_has_prefix_basic_and_case_sensitive(self):
        self.assertTrue(self.trie.has_prefix("app"))
        self.assertTrue(self.trie.has_prefix("App"))
        self.assertTrue(self.trie.has_prefix("ban"))
        self.assertTrue(self.trie.has_prefix("cat"))
        self.assertFalse(self.trie.has_prefix("bat"))
        self.assertFalse(self.trie.has_prefix("apx"))

    def test_has_prefix_empty_and_empty_trie(self):
        self.assertTrue(self.trie.has_prefix(""))

        empty_trie = Homework()
        self.assertFalse(empty_trie.has_prefix(""))
        self.assertFalse(empty_trie.has_prefix("a"))

    def test_delete_updates_both_methods(self):
        self.trie.delete("application")
        self.assertEqual(self.trie.count_words_with_suffix("ion"), 0)
        self.assertTrue(self.trie.has_prefix("app"))  # залишились apple, apply

        self.trie.delete("apple")
        self.trie.delete("apply")
        self.assertFalse(self.trie.has_prefix("appl"))
        self.assertTrue(self.trie.has_prefix("App"))

    def test_invalid_input_types(self):
        for invalid in (None, 123, 45.6, ["a"], {"a": 1}):
            with self.subTest(invalid=invalid):
                with self.assertRaises(TypeError):
                    self.trie.count_words_with_suffix(invalid)
                with self.assertRaises(TypeError):
                    self.trie.has_prefix(invalid)

    def test_large_dataset_performance(self):
        big_trie = Homework()
        n = 20000
        for i in range(n):
            big_trie.put(f"item_{i}_suffix", i)

        start = time.perf_counter()
        suffix_count = big_trie.count_words_with_suffix("_suffix")
        prefix_exists = big_trie.has_prefix("item_19999_")
        elapsed = time.perf_counter() - start

        self.assertEqual(suffix_count, n)
        self.assertTrue(prefix_exists)
        self.assertLess(elapsed, 1.0)


if __name__ == "__main__":
    unittest.main()