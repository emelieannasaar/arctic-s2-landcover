import numpy as np
def ndvi(nir, red):
    nir = np.asarray(nir, dtype=float)
    red = np.asarray(red, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return (nir - red) / ( nir + red)

nir = np.array([[0.45, 0.02, 0.30],
                [0.75, 0.40, 0.00]])
red = np.array([[0.05, 0.05, 0.25],
                [0.85, 0.06, 0.00]])

print(ndvi(nir, red))