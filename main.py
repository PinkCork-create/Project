# Задание 4
num_value = 5
another_num = num_value
print(id(another_num))
print(id(num_value))
num_value = 10
# ( id() num_value изменился из-за того что он ссылается на другой объект в оперативной памяти, а id another_num не изменился из-за того что объект в оперативной памяти остался тем-же что и первоначально
print(num_value, id(num_value))
print(another_num, id(another_num))

list_a = [1, 2, 3]
list_b = list_a
print(id(list_a))
print(id(list_b))
list_a [0] = 99
# не знаю что не так у меня ничего не поменялось
print(list_a, id(list_a))
print(list_b, id(list_b))

list_x = [10, 20]
list_y = list_x
print(id(list_x))
print(id(list_y))
list_x = [30, 40]
print(list_x, id(list_x)) # он изменился из-за того что я присвоил переменной новое значение
print(list_y, id(list_y)) # он не изменился из-за того что он ссылался на объект в оперативной памяти


# Задание 5.
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(matrix[1][2])
matrix[0][0] = 100
print(matrix)

data_item = 123
print(data_item, type(data_item))
data_item = 'hellow world'
print(data_item, type(data_item))





