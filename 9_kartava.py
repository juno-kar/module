coeffs = [2, 2, 0, -1, 1, 2, 7]

print(f"{len(coeffs)} коефіцієнтів полінома:")
print(f"\033[31m{' '.join(map(str, coeffs))}\033[0m")

x_input = input("Введіть дійсне число х: \033[34m")
print("\033[0m", end="") 

x = float(x_input.replace(',', '.'))

result = 0
for a in coeffs:
    result = result * x + a

if result > 2000000000:
    print("\033[31mВідбулося переповнення!\033[0m")
else:
    formatted_result = f"{result:.2f}".replace('.', ',')
    print(f"\033[31mP({x_input}) = {formatted_result}\033[0m")