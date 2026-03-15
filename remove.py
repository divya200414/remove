Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=["java","c","ml","ds"]

a.sort()
a
['c', 'ds', 'java', 'ml']
b=-[9,0,87,3,4,5,2]
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    b=-[9,0,87,3,4,5,2]
TypeError: bad operand type for unary -: 'list'
b.sort()
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    b.sort()
NameError: name 'b' is not defined
b=[9,0,87,3,4,5,2]
b.sort()
>>> b
[0, 2, 3, 4, 5, 9, 87]
>>> r#everse
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    r#everse
NameError: name 'r' is not defined
>>> #reverse
>>> a=["white","black","red"]
>>> a.reverse()
>>> a
['red', 'black', 'white']
>>> #remove
>>> a=["html","css","js"]
>>> a.pop()
'js'
>>> a.pop("js")
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    a.pop("js")
TypeError: 'str' object cannot be interpreted as an integer
>>> a.remove("js")
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    a.remove("js")
ValueError: list.remove(x): x not in list
>>> a
['html', 'css']
>>> a.remove(js)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    a.remove(js)
NameError: name 'js' is not defined
>>> a.remove("js")
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    a.remove("js")
ValueError: list.remove(x): x not in list
>>> a
['html', 'css']
>>> a={"js"]
SyntaxError: closing parenthesis ']' does not match opening parenthesis '{'
>>> a=["js"]
>>> a.remove("js")
>>> a
[]
>>> a=["mango","kiwi","dragon"]
>>> len(a)
3
>>> b="mango"
>>> len(b)
5
