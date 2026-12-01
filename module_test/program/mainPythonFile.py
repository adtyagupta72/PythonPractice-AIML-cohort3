# from sys import path
# path.append('..\\module') 

# import moduleFile

# print(__name__)

# # print("Counter: ", moduleFile.__counter)

# print(moduleFile.suml([10, 20, 30, 40, 50]))
# print(moduleFile.prodl([10, 20, 30, 40, 50]))

from sys import path
path.append('..//packages//extraFile.zip')

# import extra.iota   # Package

# print(extra.iota.funI())

# from extra.iota import funI, fun2

# print(funI())
# print(fun2())

# import extra.good.best.sigma
# from extra.good.best.tau import funT
# print(extra.good.best.sigma.funS())
# print(funT())
# import extra.good.best.sigma as sig
# import extra.good.alpha as alp
# print(sig.funS())
# print(alp.funA())
import extra.good.best.sigma as sig
import extra.good.alpha as alp
from extra.iota import funI
from extra.good.beta import funB
print(sig.funS())
print(alp.funA())
print(funI())
print(funB())
