import numpy as np

def ctof(temp):
    return temp * (9/5) + 32.0

def ctok(temp):
    return temp + 273.15

def convertAndStore(fname, data, func):
    converted = func(data)
    converted = np.round(converted, decimals=2)

    try:
        np.savetxt(fname, converted, delimiter=',', fmt='%.2f')
    except IOError:
        print(IOError)
    else:
        print(f"{fname} has been saved")

# load data
data = np.genfromtxt("temperatures.csv", delimiter=',', dtype=np.float32)[1::, 1::]

convertAndStore("Fahrenheit.csv", data, ctof)
convertAndStore("Kelvin.csv", data, ctok)