# Maths and Further Maths Algorithms

Python programs that work through A-level Maths and Further Maths questions step by step, showing the working and giving exact answers the way a mark scheme would.

Written in Python with help from AI tools, following the Edexcel A-level specification.

## Complex numbers: modulus-argument form

`complex-numbers/modulus_argument_form.py` takes a complex number z = x + yi and finds:

- its modulus |z|, as an exact surd where possible
- its argument arg(z), as a multiple of π where possible, using the principal argument (−π < θ ≤ π)
- z written in modulus-argument form, r(cos θ + i sin θ)

You can type the real and imaginary parts as whole numbers, decimals, fractions or surds, e.g. `2`, `-0.5`, `3/4`, `√3`, `2√3` or `(-3√3)/4`.

### Example

```
Enter Re(z) of the complex number:  1
Enter Im(z) of the complex number:  1
(1+1j)

|(1+1j)| = √((1.0)^2 + (1.0)^2) = √2

arg((1+1j)) = tan⁻¹(1.0/1.0)= π/4

√2(cos(π/4) + i sin(π/4))
```

### How it works

1. **Reading the input:** a small parser turns text such as `(-3√3)/4` into a number.
2. **Modulus:** works out |z| = √(x² + y²), then turns the decimal back into a simplified surd by finding the largest square factor.
3. **Argument:** picks the right rule for the quadrant z is in (for example π − tan⁻¹(y/|x|) in the second quadrant), and shows that working.
4. **Exact form:** checks whether the angle is a simple fraction of π, so it can print `π/4` instead of `0.79`.

### Running it

You need Python 3, and nothing else to install. In Terminal, from this folder:

```bash
python3 complex-numbers/modulus_argument_form.py
```

## Planned

- More complex-number questions, such as converting from modulus-argument form back to x + yi
- Trigonometry questions
