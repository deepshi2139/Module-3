def remove(s, n):
    a = ""
    for i in range(len(s)):
        if i != n:
            a += s[i]
    return a

text = input("Enter a string: ")
index = int(input("Enter the index to remove: "))
print("Modified string:", remove(text, index))

output:
Enter a string: Python
Enter the index to remove: 2
Modified string: Pyhon
