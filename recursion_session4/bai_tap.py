#bai_1 ------------------

def sum_even(n):
    if n < 2:
        return 0
    if n % 2 != 0:
        return sum_even(n - 1)
    return n + sum_even(n - 2)

print(sum_even(0))
print(sum_even(7))




#bai_2 -----------------

def tich_n(n):
    n = abs(n)
    if n < 10:
        return n
    return (n % 10) * tich_n(n // 10)


print(tich_n(234)) 
print(tich_n(-105)) 
print(tich_n(0))    

#bai_3 ------------------

def count_appear(array , find_number , index=0):
    if index >= len(array):
        return 0
    count = 1 if array[index] == find_number else 0
    return count + count_appear(array ,find_number , index + 1)

print(count_appear([1, 2, 3, 2, 4, 2], 2))


#bai_4 -----------------------


def first_found(array , input_number , index= 0 ):
    if index >= len(array):
        return -1
    if array[index] == input_number:
        return index
    return first_found(array , input_number , index + 1)

print(first_found([8, 8, 3, 8, 2], 8))


#bai_5 --------------------------

def uclin_oclit(a , b):
    a,b = abs(a) , abs(b)
    if b == 0:
        return a 
    return uclin_oclit(b , a%b)

print(uclin_oclit(45,18))

#bai_7 ------------------------------

