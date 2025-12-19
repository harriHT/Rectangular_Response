# sincosModel.py (modified for Flask)

import numpy as np

def angularDistribution(a, b, h):

    angleCritical = np.arctan(h/a)
    kulmat = np.arange(0,361,0.1)
    x = kulmat*np.pi/180

    y_theoretical = []
    for i in range(len(x)):
        if x[i] < np.pi/2 + angleCritical or x[i] > 1.5 * np.pi - angleCritical:
            y = a * np.abs(np.cos(x[i])) + b * np.abs(np.sin(x[i]))
        else:
            s = h * np.abs(np.tan(np.pi-x[i]))
            y = a * np.abs(np.cos(x[i])) * ( s/a) + b * np.abs(np.sin(x[i]))
        y_theoretical.append(y)
    y_normalized = np.array(y_theoretical) / np.max(y_theoretical)

    # return arrays as Python lists for JSON
    return list(kulmat), list(y_normalized)
