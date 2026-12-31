"""The Cosmos in Code: Chapter 1, Foundations

Section: Distance and parallax
"""

# %%
parallax = 768.07           # Proxima Centauri, in mas

d_pc = 1000 / parallax      # distance in parsecs
d_ly = d_pc * 3.2616        # 1 pc = 3.2616 light years
d_au = d_pc * 206265        # 1 pc = 206265 au

print(f'Distance: {d_pc:.3f} pc')
print(f'        = {d_ly:.2f} light years')
print(f'        = {d_au:,.0f} au')


# %%
parallax = 0.50             # mas
error = 0.25                # mas

print(f'Relative error: {error / parallax:.0%}')
print(f'Distance from 1/parallax: {1000 / parallax:.0f} pc')
print(f'Range: {1000 / (parallax + error):.0f}'
      f' to {1000 / (parallax - error):.0f} pc')
