import pandas as pd

def biseccion(function, xu, xl, error):
    if function(xu) * function(xl) > 0:
        return None, None

        # Inicializar el dataframe
    df = pd.DataFrame(
            columns=["xu", "xl", "xr", "f(xu)", "f(xl)", "f(xr)", "f(xl)f(xr)", "Error"]
    )

    xr = (xl + xu) / 2
    fxu = function(xu)
    fxl = function(xl)
    fxr = function(xr)

    fxl_xu = fxl * fxr
    error_actual = xu - xr

    df.loc[len(df)] = [xu, xl, xr, fxu, fxl, fxr, fxl_xu, error_actual]

    while error_actual > error:
        if fxl_xu < 0:
            xu = xr
        elif fxl_xu > 0:
            xl = xr
        elif fxl_xu == 0:
            return xr, df

        xr = (xl + xu) / 2
        fxu = function(xu)
        fxl = function(xl)
        fxr = function(xr)

        fxl_xu = fxl * fxr
        error_actual = xu - xr

        df.loc[len(df)] = [xu, xl, xr, fxu, fxl, fxr, fxl_xu, error_actual]

    return xr, df