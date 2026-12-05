print("===== SIMPLE CALCULATOR =====")
while True:
    cal1 = float(input('First number: '))
    sym = input('Sign: ')
    cal2 = float(input('Second number: '))

    if sym == '+':
        result = cal1 + cal2

    elif sym == '-':
        result = cal1 - cal2

    elif sym == '*':
        result = cal1 * cal2

    elif sym == '/':
        if cal2 == 0:
            print("Zero can't be divided")
            result = None
        else:
            result = cal1 / cal2

    else:
        print('Not added yet')
        result = None

    if result is not None:
        print(f'Result: {result}')

    again = input('Again? (y/n): ')
    option = ['yes', 'no', 'y', 'n']

    if again == option[0] or again == option[2]:
        continue
    else:
        break

print('Calculator closed.')
