Python 3.11.3 (tags/v3.11.3:f3909b8, Apr  4 2023, 23:49:59) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> def func_taboada(numero):
...   for multiplicador in range(0, 11):
...     print('='*10)
...     print(f'{numero} x {multiplicador} = {numero*multiplicador}')
...     valor = int(input('Digite um numero ')) #pedindo um valor pro usuario
