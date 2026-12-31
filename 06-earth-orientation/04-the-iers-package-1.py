from iers import EOP

eop = EOP(kind=3)
table = eop.table
print(table[['mjd', 'px', 'py', 'ut1_tai']].head(3))
print(table[['mjd', 'px', 'py', 'ut1_tai']].tail(3))
