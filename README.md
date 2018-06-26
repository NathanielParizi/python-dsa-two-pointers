# Two pointers in Python

Check a palindrome by moving two pointers inward and skipping punctuation.

## Worked test case

```python
import unittest
from solution import palindrome

class Example(unittest.TestCase):
    def test_example(self):
        self.assertTrue(palindrome('A man, a plan, a canal: Panama!'))
```

## Big O complexity

O(n) time and O(1) auxiliary space.

## Run the tests

```sh
python3 -m unittest -v
```
