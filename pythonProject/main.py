# STUDENT NAME & ID

# Q1
import re

q1 = "ABCD+++1234+EFGH++****"

result = re.sub(r'\++', '-', q1)
print(result) # prints ABCD-1234-EFGH-****

# Q2
q2 = re.findall("[0-9]", "123345678") # list comprehension
print(len(q2), 'numbers in q2 list')
print(q2)

# Q3

# Q4

# Q5
