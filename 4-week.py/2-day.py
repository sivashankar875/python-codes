n = 1234
total = 0

while n > 0:
    total += n % 10   # add last digit
    n //= 10          # remove last digit

print("Sum of digits:", total)   # Output: 10

### #27 Reverse an Integer Digit by Digit *(Wipro, Amazon)*
n = 1234
res = 0

while n > 0:
    res = res * 10 + n % 10
    n //= 10

print("Reversed:", res)   # Output: 4321


### #29 Check Palindrome Number (no string) *(Infosys, Microsoft)*
n = 121
original = n
res = 0

while n > 0:
    res = res * 10 + n % 10
    n //= 10

if original == res:
    print("Palindrome")
else:
    print("Not a palindrome")

