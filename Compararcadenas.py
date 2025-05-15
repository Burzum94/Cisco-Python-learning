#Comparar cadenas

"""
== Igual igual
!= Diferente de
> Mayor que
>= Mayor o que
< Menor que 
<= Menor que
"""
a = "alfa"
b = "Alfa"
c = a == b
d = a != b

print(c)
print(d)

# Demostración de la función sorted():
first_greek = ['omega', 'alpha', 'pi', 'gamma']
first_greek_2 = sorted(first_greek)

print(first_greek)
print(first_greek_2)

print()

#Convertir un numero int o float a string

itg = 13
flt = 1.3
si = str(itg)
sf = str(flt)

print(si + ' ' + sf)

#Convertir un string a numero float o int

si = '13'
sf = '1.3'
itg = int(si)
flt = float(sf)

print(itg + flt)

s1 = '¿Dónde están las nieves de antaño?'
s2 = s1.split()
print(s2)
s3 = sorted(s2)
print(s3)
print(s3[1])

"""
1. Las cadenas se pueden comparar con otras cadenas utilizando operadores de comparación generales, pero compararlas con 
números no da un resultado razonable, porque ninguna cadena puede ser igual a ningún otro número. Por ejemplo:

string == number es siempre False (falso).
string != number es siempre True (verdadero).
string >= number siempre genera una excepción.
2. El ordenamiento de listas de cadenas se puede realizar mediante:

Una función llamada sorted(), crea una nueva lista ordenada.
Un método llamado sort(), el cual ordena la lista en el momento.
3. Un número se puede convertir en una cadena empleando la función str().

4. Una cadena se puede convertir en un número (aunque no todas las cadenas) empleando ya sea la función int() o float(). 
La conversión falla si la cadena no contiene un número válido (se genera una excepción en dicho caso).
"""
    
