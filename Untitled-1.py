words = ["python", "lambda", "map", "filter", "function"]

print(list(map(lambda y: len(y), filter(lambda x: len(x) > 4, words))))
