Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indexing
a="vijayawada"
a[0]
'v'
a[9]
'a'
b="i am in class"
a[8]+a[9]+a[10]+a[11]+a[12]
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    a[8]+a[9]+a[10]+a[11]+a[12]
IndexError: string index out of range
b[8]+b[9]+b[10]+b[11]+b[12]
'class'
a[5]+a[6]
'aw'
b[5]+b[6]
'in'
c="vijayawada is a royal city"
c[16]+c[17]+c[18]+c[19]+c[20]
'royal'
c[22]+c[23]+c[24]+c[25]
'city'
c[0]+c[1]+c[2]+c[3]+c[4]+c[5]+c[6]+c[7]+c[8]+c[9]
'vijayawada'
d="vizag is a city of destiny"
d[0]+d[1]+d[2]+d[3]+d[4]
'vizag'
c[11]+c[12]+c[13]+c[14]
'is a'
d[11]+d[12]+d[13]+d[14]
'city'
d[19]+d[20]+d[21]+d[22]+d[23]+d[24]+d[25]
'destiny'
a="codegnan it solutions"
b="i love python"
a[12]+a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
'solutions'
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[6]+a[7]+a[8]
'codegnan '
a[9]+a[10]
'it'
b[2]+b[3]+b[4]+b[5]
'love'
b[7]+b[8]+b[9]+b[10]+b[11]+b[12]
'python'
#slicing
a="codegnan"
a[0:3]
'cod'
a[0:4]
'code'
a[4:8]
'gnan'
a[:4]
'code'
a[4:]
'gnan'
a="work until you succeed"
a[15:21]
'succee'
a[15:22]
'succeed'
a[11:14]
'you'
a[8:13]
'il yo'
a[0:4]
'work'
b= "simple is better than complex"
b[0;6]
SyntaxError: invalid syntax
b[0:6]
'simple'
b[10:16]
'better'
b[17:21]
'than'
b[22:29]
'complex'
a="kill them with your success"
b="all is well"
a[-15:-20]
''
a[-17:-13]
'with'
>>> a[-7:-1]
'succes'
>>> a[-8:-1]
' succes'
>>> a[-7:0]
''
>>> a[-12:-9]
'you'
>>> a[-27:-23]
'kill'
>>> a[-7:]
'success'
>>> a[-7:-5]
'su'
>>> b[-7:5]
'i'
>>> a[-11:-8]
'our'
>>> b[-4:]
'well'
>>> b[-11:-8]
'all'
>>> a="cloud computing"
>>> a[::3]
'cucpi'
>>> a[::5]
'c u'
>>> a[::7]
'cog'
>>> a[::4]
'cdmi'
>>> a="machine learning"
>>> a[1:7:2]
'ahn'
>>> a[2:14:3]
'cnlr'
>>> a[3:15:5]
'hli'
>>> a[5:12:2]
'n er'
>>> a="python course"
>>> a[::-1]
'esruoc nohtyp'
>>> a[::1]
'python course'
