# # # import numpy as np

# # # marks = np.array([45, 67, 89, 56, 78])

# # # print(marks)
# # # print(np.mean(marks))
# # # print(np.max(marks))
# # # print(np.min(marks))

# # # import  numpy as np
# # # a = np.array([10,20,30,40])
# # # print(a.ndim)

# # # import numpy as np
# # # a = np.array([[10,20,30],
# # #               [40,50,60]])
# # # print(a.shape)

# # # print(np.__version__)

# # # a = np.array([1,2,3,4])
# # # a = a*2
# # # print(a)


# # # array = np.array([[['a','b','c'],['d','e','f'],['g','h','i']],
# # #                   [['j','k','l'],['m','n','o'],['p','q','r']],
# # #                   [['s','t','u'],['v','w','x'],['y','z','_']]])

# # # word = array[0,0,0]+array[1,0,0]+array[0,1,1]+array[0,1,1]+array[1,1,0]
# # # print(word)

# # # import numpy as np
# # # a = np.array([[10,20,30],
# # #               [40,50,60],
# # #               [70,80,90],
# # #               [100,120,110]])

# # # # print(a[1:2:2])
# # # print(a[1:,2])

# # import numpy as np
# # a = np.array([1,4,7])
# # b = np.array([4,5,6])
# # # print(np.sqrt(a))
# # # print(np.round(a))
# # # print(np.ceil(a))
# # # print(np.floor(a))

# # print(np.pi*a **2)
# # print(np.pi*2*a)

# import numpy as np 

# a = np.array([[70,80,90],[7,8,9]])
# b = np.array([10,20,30])
# print(a.ndim)
# print(a.shape)
# print(marks.size)
# print(marks.dtype)

# print(marks[-2,-2])

# print(a-b)
# print(a+b)
# print(a/b)
# print(a*b)

# import numpy as np

# marks = np.array([45,67.54,46.43,98.5,80,57])

# print(np.sum(marks))
# print(np.mean(marks))
# print(np.median(marks))
# print(np.max(marks))
# print(np.min(marks))
# print(np.sqrt(marks))
# print(np.std(marks))
# print(np.ceil(marks))
# print(np.floor(marks))
# print(np.round(marks))

# import numpy as np

# a = np.array([
#     [10,20,30],
#     [40,50,60],
#     [70,80,90],
#     [100,120,110]
# ])
# print(np.sum(a, axis=0))
# print(np.sum(a, axis=1))

# import numpy as np

# marks = np.array([43,34,54,65,32,75,25])
# print(marks[marks > 50])
# print(marks[marks < 40])
# print(marks[marks == 48])

# print(marks[(marks>40)&(marks < 80)])
# print(max(marks))

# import numpy as np
# marks = np.array([80,45,90,30,65,95,30,95])
# print(np.sort(marks))
# print(np.sort(marks)[::-1])
# print(np.where(marks == 96))

# print(np.where(marks > 60))
# print(np.unique(marks))

# import numpy as np
# sales = np.array([500,200,800,200,1000,500,300])
# print(np.sort(sales))
# print(np.sort(sales)[::-1])
# print(np.unique(sales))
# print(np.where(sales==200))

# import numpy as np
# sales = np.array([200, 400, 600, 800, 1000])
# print(np.sum(sales))
# print(np.mean(sales))
# print(np.max(sales))
# print(np.min(sales))

# import numpy as np
# marks = np.array([25, 45, 60, 32, 80, 90, 15])
# print(marks[marks>40])