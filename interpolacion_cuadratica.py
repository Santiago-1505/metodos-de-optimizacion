import pandas as pd

def interpolacion_cuadratica(x0, x1, x2, f, error, mode=1):
    iteraciones = []
    max_iter = 1000
    iter_count = 0

    while True:
        iter_count += 1
        if iter_count > max_iter:
            raise ValueError("No converge (máximo de iteraciones alcanzado)")

        fx0, fx1, fx2 = f(x0), f(x1), f(x2)

        numerador = (
            fx0 * (x1**2 - x2**2) + fx1 * (x2**2 - x0**2) + fx2 * (x0**2 - x1**2)
        )
        denominador = 2 * fx0 * (x1 - x2) + 2 * fx1 * (x2 - x0) + 2 * fx2 * (x0 - x1)

        if abs(denominador) < 1e-12:
            raise ValueError("Denominador cercano a cero")

        x3 = numerador / denominador

        if abs(x3 - x1) < 1e-12:
            raise ValueError("El método se estancó")

        fx3 = f(x3)
        error_actual = abs(x3 - x1)

        iteraciones.append([x0, x1, x2, x3, fx0, fx1, fx2, fx3, error_actual])

        match mode:
            case 1:
                if x3 >= x1 and fx3 > fx1:
                    x0 = x1
                    x1 = x3
                elif x3 >= x1 and fx3 < fx1:
                    x2 = x3
                elif x3 < x1 and fx3 < fx1:
                    x0 = x3
                elif x3 < x1 and fx3 > fx1:
                    x2 = x1
                    x1 = x3

            case 2:
                if x3 >= x1 and fx3 < fx1:
                    x0 = x1
                    x1 = x3
                elif x3 >= x1 and fx3 > fx1:
                    x2 = x3
                elif x3 < x1 and fx3 > fx1:
                    x0 = x3
                elif x3 < x1 and fx3 < fx1:
                    x2 = x1
                    x1 = x3

        if error_actual <= error:
            break

    return x3, pd.DataFrame(
        iteraciones,
        columns=["x0", "x1", "x2", "x3", "f(x0)", "f(x1)", "f(x2)", "f(x3)", "Error"],
    )