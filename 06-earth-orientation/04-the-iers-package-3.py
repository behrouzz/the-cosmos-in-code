from iers import EOP

old = EOP(kind=4).table
print(old.head(3))
