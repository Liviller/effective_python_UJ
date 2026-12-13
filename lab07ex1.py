import argparse
import math
import sys

def parse_arguments():
    parser = argparse.ArgumentParser(add_help=False)

    parser.add_argument("function", type=str)

    parser.add_argument(
        "-x0", "--start",
        type=float,
        default=1.0,
    )
    parser.add_argument(
        "-h", "--step",
        type=float,
        default=1e-5
    )
    parser.add_argument(
        "-n", "--max-iter",
        type=int,
        default=100
    )
    parser.add_argument(
        "-e", "--epsilon",
        type=float,
        default=1e-7,
        help="Dokładność obliczeń / warunek stopu (domyślnie: 1e-7)"
    )

    # Ręcznie dodana flaga pomocy (tylko --help)
    parser.add_argument(
        "--help",
        action="help",
        default=argparse.SUPPRESS,
        help="Wyświetla tę wiadomość pomocy i kończy działanie programu."
    )

    return parser.parse_args()

def create_function(expr: str): #FUNKCJA WYGENEROWANA PRZEZ CHATA DO KONWERSJI ZE STRINGA NA FUNKCJE
    """Kompiluje tekstowy wzór funkcji do bezpieczniejszej postaci wykonywalnej."""
    # Udostępniamy funkcje z modułu math (np. sin, cos, exp, log) bezpośrednio oraz przez 'math.'
    allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
    allowed_names["math"] = math
    def f(x):
        allowed_names["x"] = x
        return eval(expr, {"__builtins__": {}}, allowed_names)
    return f

def derivative(f, x, h) -> float:
    return (f(x + h) - f(x - h)) / (2 * h)

def newtons_method(f, x0, h, max_iter, eps):
    x = x0
    for i in range(1, max_iter + 1):
        fx = f(x)
        if abs(fx) < eps:
            return x
        dfx = derivative(f, x, h)
        x_next = x - fx / dfx

        if abs(x_next - x) < eps:
            return x_next

        x = x_next
    return x


args = parse_arguments()
f = create_function(args.function)
root = newtons_method(
    f=f,
    x0=args.start,
    h=args.step,
    max_iter=args.max_iter,
    eps=args.epsilon
)

print(root)