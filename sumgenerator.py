import random

import numpy as np
from typing import List
from Sum import Sum


def generateSums(count: int) -> List[Sum]:
    add_sum_count = count // 2
    print(add_sum_count)
    mul_sum_count = (count - add_sum_count) // 2
    print(mul_sum_count)
    div_sum_count = count - add_sum_count - mul_sum_count
    print(div_sum_count)

    addnumbers1 = np.random.choice(99, size=add_sum_count, replace=True).tolist()
    for index, item in enumerate(addnumbers1):
        addnumbers1[index] = item + 10
    addnumbers2 = np.random.choice(99, size=add_sum_count, replace=True).tolist()
    for index, item in enumerate(addnumbers2):
        addnumbers2[index] = item + 10

    for index, item in enumerate(addnumbers1):
        if addnumbers2[index] > addnumbers1[index]:
            addnumbers1[index], addnumbers2[index] = addnumbers2[index], addnumbers1[index]

    addsub = [Sum(item, addnumbers2[index], random.choice(["+", "+", "-"])) for index, item in enumerate(addnumbers1)]

    mulnumbers1 = np.random.choice(99, size=mul_sum_count, replace=True).tolist()
    mulnumbers2 = np.random.choice(99, size=mul_sum_count, replace=True).tolist()

    for index, item in enumerate(mulnumbers1):
        mulnumbers1[index] = item + 5
    for index, item in enumerate(mulnumbers2):
        mulnumbers2[index] = item + 5


    divnumbers1 = []
    divnumbers2 = np.random.choice(9, size=div_sum_count, replace=True).tolist()
    for index, item in enumerate(divnumbers2):
        divnumbers2[index] = item + 5
    for item in divnumbers2:
        divnumbers1.append(item * random.randint(11, 99))

    mul = [Sum(item, mulnumbers2[index], "*") for index, item in enumerate(mulnumbers1)]
    div = [Sum(item, divnumbers2[index], "/") for index, item in enumerate(divnumbers1)]

    a = addsub
    b = mul
    c = div
    a.extend(b)
    a.extend(c)
    questions = a
    random.shuffle(questions)
    return questions
