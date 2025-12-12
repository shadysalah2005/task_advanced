# task1
products = [" LAPTOP ", "phone ", " Tablet", "CAMERA "]

cleaned_products = list(map(lambda p: p.strip().title(), products))

print(f"Original: {products}")
print(f"Cleaned:  {cleaned_products}")

# ------------------------------------------------------------------------------
#task2
celsius = [0, 10, 20, 30, 40]

fahrenheit = list(map(lambda c: (9/5) * c + 32, celsius))

print(f"Celsius:    {celsius}")
print(f"Fahrenheit: {fahrenheit}")

# ------------------------------------------------------------------------------
#task3
nums = [1, 2, 3, 4, 5]


transformed_nums = list(map(lambda x: x**2 + 10, nums))

print(f"Original:    {nums}")
print(f"Transformed: {transformed_nums}")

# ------------------------------------------------------------------------------
#task4
words = ["python", "lambda", "programming", "map", "function"]

char_tuples = list(map(lambda w: (w[0], w[-1]), words))

print(f"Words:   {words}")
print(f"Tuples:  {char_tuples}")

# ------------------------------------------------------------------------------
#task5
marks = [[45, 80, 70], [90, 60, 100], [88, 76, 92]]

adjusted_marks = list(map(
    lambda row: list(map(lambda x: round(x * 1.05), row)),
    marks
))

print(f"Original Marks:  {marks}")
print(f"Adjusted Marks:  {adjusted_marks}")

# ------------------------------------------------------------------------------
#task6
data = [15, 25, 35, 40, 50]

data_min = min(data)
data_max = max(data)
data_range = data_max - data_min

normalized_data = list(map(
    lambda x: (x - data_min) / data_range if data_range != 0 else 0,
    data
))

print(f"Original Data:     {data}")
print(f"Normalized Data:   {normalized_data}")

# ------------------------------------------------------------------------------
#task7
sentences = [
    "Python is fun",
    "map and lambda are powerful",
    "list comprehensions are awesome"
]

word_lengths = list(map(
    lambda s: list(map(lambda w: len(w), s.split())),
    sentences
))

print(f"Sentences:     {sentences}")
print(f"Word Lengths:  {word_lengths}")