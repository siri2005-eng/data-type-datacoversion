Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#int
int(3)
3
int(9.7)
9
int("ih")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    int("ih")
ValueError: invalid literal for int() with base 10: 'ih'
int(5=7j)
SyntaxError: expression cannot contain assignment, perhaps you meant "=="?
int(true)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> INT
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    INT
NameError: name 'INT' is not defined. Did you mean: 'int'?
>>> 
>>> int(True)
1
>>> int(False)
0
>>> #float
>>> float(4.8)
4.8
>>> float(4+7j)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float(4+7j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float(True)
1.0
>>> float(False)
0.0
>>> #str()
>>> str(5)
'5'
>>> str("python")
'python'
>>> #bool
>>> bool(8)
True
>>> bool"hello")
SyntaxError: unmatched ')'
>>> bool("hello")
True
>>> bool(5+7j)
True
