# import numpy as np
import pandas as pd
# marks=np.array([
#     [78,82,72,86],
#     [38,70,72,75],
#     [88,92,85,74],
#     [35,55,42,63]
# ])
# print(f"{marks}")
data={
    "Python":[78,82,72,86],
    "DSA":[38,70,72,75],
    "ADBMS":[88,92,85,74],
    "NTIM":[35,55,42,63]
}
df = pd.DataFrame(data)
print(data)