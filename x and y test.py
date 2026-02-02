Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> 
>>> x=12
>>> y=7
>>> x+=y
>>> print(x)
19
>>> x-=y
... print(x)
SyntaxError: multiple statements found while compiling a single statement
>>> x-=y
>>> print(x)
12
>>> x*=y
>>> print(x)
84
>>> x/=y
>>> print(x)
12.0
>>> x%=y
>>> print(x)
5.0
>>> x**=y
>>> print(x)
78125.0
>>> x//=y
>>> print(x)
11160.0
