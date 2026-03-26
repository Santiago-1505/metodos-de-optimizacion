import pandas as pd

def falsa_posicion(funcion, xu, xl, error):
    if funcion(xu) * funcion(xl) >= 0:
        print("La función no cambia de signo en el intervalo dado.")
        return None, None
    rows = []
    xr = xu - (funcion(xu) * (xl - xu)) / (funcion(xl) - funcion(xu))
    decicion = funcion(xr) * funcion(xl)
    rows.append([xu, xl, xr, funcion(xr), xu-xr])
    while xu - xr > error:
        if decicion < 0:
            xu = xr
        elif decicion > 0:
            xl = xr
        else:
            print("xr es la raíz exacta.")
            return xr,pd.DataFrame(rows, columns=["xu", "xl", "xr", "f(xr)", "Error"])

        xr = xu - (funcion(xu) * (xl - xu)) / (funcion(xl) - funcion(xu))
        decicion = funcion(xr) * funcion(xl)
        rows.append([xu, xl, xr, funcion(xr), xu-xr])
    return xr, pd.DataFrame(rows, columns=["xu", "xl", "xr", "f(xr)", "Error"])
