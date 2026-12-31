import erfa

DD2R, DR2D = erfa.DD2R, erfa.DR2D

for epoch in (2000.0, 14000.0):
    pole = erfa.ltpequ(epoch)
    ra_p, dec_p = erfa.c2s(pole)
    ra_h = ra_p * DR2D / 15 % 24
    print(f"year {epoch:7.1f}: RA = {ra_h:6.3f} h, "
          f"Dec = {dec_p * DR2D:+7.3f} deg")

# bright star Vega, ICRS
ra_v  = 279.234583 * DD2R
dec_v = 38.783694 * DD2R
ra_p, dec_p = erfa.c2s(erfa.ltpequ(14000.0))
sep = erfa.seps(ra_p, dec_p, ra_v, dec_v) * DR2D
print(f"distance from Vega: {sep:.1f} deg")
