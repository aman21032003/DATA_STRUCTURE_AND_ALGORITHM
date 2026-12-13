from os import *
from sys import *
from collections import *
from math import *


class TrieNode:
    def __init__(self):
        self.children = {}
        self.count_prefix = 0
        self.end_count = 0


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
            node.count_prefix += 1
        node.end_count += 1

    def countWordsEqualTo(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return 0
            node = node.children[ch]
        return node.end_count

    def countWordsStartingWith(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return 0
            node = node.children[ch]
        return node.count_prefix

    def erase(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return
            node = node.children[ch]
            node.count_prefix -= 1
        node.end_count -= 1


# Creating Trie object
trie = Trie()

# Insert words
trie.insert("apple")
trie.insert("apple")
trie.insert("app")
trie.insert("application")
trie.insert("banana")

# Count words equal to
print(trie.countWordsEqualTo("apple"))  # 2
print(trie.countWordsEqualTo("app"))  # 1
print(trie.countWordsEqualTo("ap"))  # 0

# Count words starting with
print(trie.countWordsStartingWith("app"))  # 4
print(trie.countWordsStartingWith("ban"))  # 1
print(trie.countWordsStartingWith("cat"))  # 0

# Erase a word
trie.erase("apple")

# Check after erase
print(trie.countWordsEqualTo("apple"))  # 1
print(trie.countWordsStartingWith("app"))  # 3
