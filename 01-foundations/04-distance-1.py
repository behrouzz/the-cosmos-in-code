parallax = 768.07           # Proxima Centauri, in mas

d_pc = 1000 / parallax      # distance in parsecs
d_ly = d_pc * 3.2616        # 1 pc = 3.2616 light years
d_au = d_pc * 206265        # 1 pc = 206265 au

print(f'Distance: {d_pc:.3f} pc')
print(f'        = {d_ly:.2f} light years')
print(f'        = {d_au:,.0f} au')
