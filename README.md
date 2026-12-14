# 💻 Data Structures and Algorithms in Python

<p align="center">
  <b>A comprehensive collection of Data Structures, Algorithms, implementations, and problem-solving solutions using Python.</b>
</p>

---

## 📌 About This Repository

This repository contains Python implementations of essential **Data Structures and Algorithms (DSA)** concepts along with coding problems and practical solutions.

It covers fundamental to advanced topics, including Arrays, Strings, Linked Lists, Stacks, Queues, Trees, Graphs, Sorting, Searching, Recursion, and Dynamic Programming.

The primary goal is to strengthen problem-solving abilities, develop logical thinking, understand algorithm efficiency, and prepare for technical coding interviews.

## 🛠️ Technologies & Tools

- **Python**
- **VS Code**
- **Jupyter Notebook**
- **Git & GitHub**
- **LeetCode** – Coding Practice

## 📚 Topics Covered

### 1. Basic Data Structures
- Arrays
- Strings
- Lists
- Tuples
- Dictionaries
- Sets
- Hashing

### 2. Linear Data Structures
- Linked Lists
- Singly Linked List
- Doubly Linked List
- Circular Linked List
- Stacks
- Queues
- Deques

### 3. Non-Linear Data Structures
- Binary Trees
- Binary Search Trees (BST)
- AVL Trees
- Heaps
- Tries
- Graphs

### 4. Searching Algorithms
- Linear Search
- Binary Search
- Search in Rotated Sorted Array
- Lower Bound and Upper Bound

### 5. Sorting Algorithms
- Bubble Sort
- Selection Sort
- Insertion Sort
- Merge Sort
- Quick Sort
- Heap Sort
- Counting Sort

### 6. Recursion & Backtracking
- Basic Recursion
- Subsets
- Permutations
- Combination Sum
- N-Queens
- Sudoku Solver

### 7. Graph Algorithms
- BFS and DFS
- Topological Sorting
- Cycle Detection
- Shortest Path Algorithms
- Dijkstra's Algorithm
- Bellman-Ford Algorithm
- Floyd-Warshall Algorithm
- Minimum Spanning Tree
- Disjoint Set Union (DSU)

### 8. Dynamic Programming
- Memoization
- Tabulation
- Fibonacci Problems
- Knapsack Problems
- Longest Common Subsequence
- Longest Increasing Subsequence
- Stock Buy and Sell Problems
- Grid-Based DP

### 9. Algorithm Analysis
- Time Complexity
- Space Complexity
- Big-O Notation
- Best, Average and Worst Case Analysis

## 🎯 Learning Objectives

- Understand fundamental and advanced data structures.
- Implement algorithms using Python.
- Develop efficient problem-solving techniques.
- Analyze time and space complexity.
- Practice coding interview questions.
- Improve logical thinking and programming skills.
- Prepare for technical interviews and competitive programming.

## 💻 Example: Binary Search

```python
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1


arr = [10, 20, 30, 40, 50]
target = 30

print(binary_search(arr, target))
```

**Output:**
```text
2
```

**Complexity Analysis:**
- Time Complexity: O(log n)
- Space Complexity: O(1)

## ⚙️ Getting Started

Clone this repository:

```bash
git clone https://github.com/aman21032003/DSA.git
```

Navigate to the project directory:

```bash
cd DSA
```

Run a Python program:

```bash
python filename.py
```

## 🚀 Future Improvements

- Add more advanced DSA concepts.
- Include optimized solutions.
- Add LeetCode and coding interview problems.
