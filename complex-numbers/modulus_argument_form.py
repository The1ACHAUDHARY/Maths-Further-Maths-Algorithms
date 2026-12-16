#Function to rewrite x + yi to r(cos(θ) + i sin(θ))
import math
import cmath
from fractions import Fraction

# Smart input parser for numbers, fractions, and surds
def parse_number(user_input):
    s = user_input.strip().replace(" ", "")

    try:
        if "/" in s:
            num_str, den_str = s.split("/", 1)
            return parse_number(num_str) / parse_number(den_str)
        if s.startswith("(") and s.endswith(")"):
            return parse_number(s[1:-1])
        if "√" in s:
            sign = -1 if s.startswith("-") else 1
            s = s.lstrip("-")
            if s.startswith("√"):
                val = float(s[1:]) if s[1:] else 1.0
                return sign * math.sqrt(val)
            else:
                parts = s.split("√")
                coef = float(parts[0])
                val = float(parts[1]) if parts[1:] and parts[1] else 1.0
                return sign * (coef * math.sqrt(val))
        return float(s)
    except ValueError:
        print("Invalid format! Please enter a number, fraction, or surd (e.g., √2, 2√3, (-3√3)/4).")
        raise

#Function to convert irrational numbers into surd format
def decimal_or_surd_form(x):
    val_squared = x ** 2
    if val_squared < 1e-10:
        return "0"

    frac_sq = Fraction(val_squared).limit_denominator(1000)
    num = frac_sq.numerator
    den = frac_sq.denominator

    def simplify_integer(n):
        root = math.sqrt(n)
        if root == int(root):
            return str(int(root))
        coef = 1.0
        rest = float(n)
        i = 2.0
        while i * i <= rest:
            if rest % (i * i) == 0.0:
                coef *= i
                rest //= (i * i)
            else:
                i += 1.0
        if rest == 1.0:
            return str(int(coef))
        elif coef == 1.0:
            return f"√{int(rest)}"
        else:
            return f"{int(coef)}√{int(rest)}"

    num_surd = simplify_integer(num)
    den_surd = simplify_integer(den)

    if den == 1:
        return num_surd
    else:
        return f"{num_surd}/{den_surd}"

#Function to find |z|
def mod_calc(x,y,z):
    mod = abs(z)
    mod = decimal_or_surd_form(mod)
    result = "|"+str(z)+"| = " + f"√(({x})^2 + ({y})^2) = {mod}"
    return result

#Function to determine values as a factor of π
def Factor_of_pi(result):
    piDivision = result / math.pi
    frac = Fraction(piDivision).limit_denominator(100)
    if abs(piDivision - float(frac)) < 1e-5:
        is_rational = True
        numerator = frac.numerator
        denominator = frac.denominator
        if numerator == 1:
            numerator = "π"
        elif numerator == -1:
            numerator = "-π"
        else:
            numerator = str(numerator) + "π"
        if denominator == 1:
            return numerator
        else:
            return f"{numerator}/{denominator}"
    else:
        is_rational = False
        result = round(result,2)
        return result

#Function to find arg(z)
def arg_calc(x,y,z):
    arg = cmath.phase(z)
    arg = Factor_of_pi(arg)
    if x > 0:
        if y >= 0:
            result = f"arg({z}) = tan⁻¹({y}/{x})= {arg}"
        else:
            result = f"arg({z}) = -tan⁻¹(|{y}|/{x}) = -tan⁻¹({decimal_or_surd_form(abs(y))}/{x}) = {arg}"
    else:
        if y >= 0:
            result = f"arg({z}) = π - tan⁻¹({y}/|{x}|) = π - tan⁻¹({y}/{decimal_or_surd_form(abs(x))}) = {arg}"
        else:
            result = f"arg({z}) = tan⁻¹(|{y}|/|{x}|) - π = tan⁻¹({decimal_or_surd_form(abs(y))}/{decimal_or_surd_form(abs(x))}) - π = {arg}"
    return result

#Function to write in form r(cos(θ) + i sin(θ))
def mod_arg_form(z):
    r = abs(z)
    r = decimal_or_surd_form(r)
    θ = cmath.phase(z)
    θ = Factor_of_pi(θ)
    result= f"{r}(cos({θ}) + i sin({θ}))"
    return result

#Main program
real_part = input("Enter Re(z) of the complex number:  ")
imaginary_part = input("Enter Im(z) of the complex number:  ")
real_part = parse_number(real_part)
imaginary_part = parse_number(imaginary_part)
z = complex(real_part,imaginary_part)
print(z)
modulus = mod_calc(real_part,imaginary_part,z)
argument = arg_calc(real_part,imaginary_part,z)
form= mod_arg_form(z)
print()
print(modulus)
print()
print(argument)
print()
print(form)