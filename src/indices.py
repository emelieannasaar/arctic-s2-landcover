import numpy as np

#NDVI
def ndvi(nir, red):
    nir = np.asarray(nir, dtype=float)
    red = np.asarray(red, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return (nir - red) / ( nir + red)

#NDWI, water

def ndwi(green, nir):
    green = np.asarray(green, dtype=float)
    nir = np.asarray(nir, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return (green - nir) / (green + nir)

#NDMI, 

def ndmi(nir, swir):
    nir = np.asarray (nir, dtype=float)
    swir = np.asarray (swir, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"): 
        return (nir -swir) / (nir + swir)

#NDSI

def ndsi(green, swir):
    green = np.asarray(green, dtype= float)
    swir = np.asarray(swir, dtype= float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return (green - swir) / (green + swir)

#TESTS

nir = np.array([[0.45, 0.02, 0.30],
                [0.75, 0.40, 0.00]])
red = np.array([[0.05, 0.05, 0.25],
                [0.85, 0.06, 0.00]])

swir = np.array([[0.20, 0.01, 0.35],      
                 [0.05, 0.18, 0.00]])

green = np.array([[0.08, 0.06, 0.20], 
                  [0.85, 0.07, 0.00]])

print("NDVI:")
print(np.round(ndvi(nir=nir, red=red), 2))
print("NDWI:")
print(np.round(ndwi(green=green, nir=nir), 2))
print("NDSI:")
print(np.round(ndsi(green=green, swir=swir), 2))
print("NDMI:")
print(np.round(ndmi(nir=nir, swir=swir), 2)) 

