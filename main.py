import os

TEXT = 'Fry one egg in brown butter until the edges lace and crisp, yolk still runny, then spoon the nutty butter over it with flaky salt: crisp, molten, toasted, one pan.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
