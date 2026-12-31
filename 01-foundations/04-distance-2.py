parallax = 0.50             # mas
error = 0.25                # mas

print(f'Relative error: {error / parallax:.0%}')
print(f'Distance from 1/parallax: {1000 / parallax:.0f} pc')
print(f'Range: {1000 / (parallax + error):.0f}'
      f' to {1000 / (parallax - error):.0f} pc')
