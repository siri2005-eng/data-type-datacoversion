Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatypes
a=5
type(a)
<class 'int'>
b=7.8
type(b)
<class 'float'>
e="python"
type(e)
<class 'str'>
f"c"
'c'

f"c"
'c'
f="c"
typ
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    typ
NameError: name 'typ' is not defined. Did you mean: 'type'?

9
>>> f="c"
>>> type(c)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    type(c)
NameError: name 'c' is not defined
>>> f="c"
>>> type(f)
<class 'str'>
>>> x=5+5j
>>> type(x)
<class 'complex'>
>>> z=6j
>>> type(z)
<class 'complex'>
>>> a=true
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    a=true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> #flote
>>> #float
>>> float(7)
7.0
>>> float(5+7)
12.0
>>> #str()
>>> str(5)
'5'
>>> str(7.8)
'7.8'
>>> ste("python")
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    ste("python")
NameError: name 'ste' is not defined. Did you mean: 'str'?
>>> str("python")
'python'
>>> str(6+9j)
'(6+9j)'
>>> str(true)
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    str(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
