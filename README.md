# Grade Rounding in Python

## English

A Python practice exercise based on HackerRank's [Grading Students challenge](https://www.hackerrank.com/challenges/grading/problem). The original exercise was part of the [Python3 Personal collection](https://github.com/jcmloiacono/Python3-Personal). These are the rules of the exercise, not a general grading policy.

Grades below 38 remain unchanged. For grades from 38 to 100, a grade is rounded up to the next multiple of five if the difference is one or two points; otherwise it stays unchanged. Input must contain integers between 0 and 100.

**Requirements:** Python 3.9 or later; no external packages are required.

```bash
python3 grade_rounding.py 73 67 38 33 39
```

Output: `75 67 40 33 40`.

The function can also be imported:

```python
from grade_rounding import round_grades

print(round_grades([38, 39, 40]))  # [40, 40, 40]
```

## Italiano

Un esercizio di pratica in Python basato sulla [sfida Grading Students di HackerRank](https://www.hackerrank.com/challenges/grading/problem). L'esercizio originale faceva parte della [raccolta Python3 Personal](https://github.com/jcmloiacono/Python3-Personal). Le regole descritte appartengono all'esercizio e non sono una politica generale di valutazione.

I voti inferiori a 38 non cambiano. Per i voti da 38 a 100, il valore viene arrotondato al multiplo di cinque successivo se la differenza è di uno o due punti; altrimenti resta invariato. L'input deve contenere numeri interi tra 0 e 100.

**Requisiti:** Python 3.9 o successivo; non sono necessarie librerie esterne.

```bash
python3 grade_rounding.py 73 67 38 33 39
```

Risultato: `75 67 40 33 40`.

La funzione può essere importata:

```python
from grade_rounding import round_grades

print(round_grades([38, 39, 40]))  # [40, 40, 40]
```
