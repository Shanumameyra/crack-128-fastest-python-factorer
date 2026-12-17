# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/Shanumameyra/crack-128-fastest-python-factorer/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/Shanumameyra/crack-128-fastest-python-factorer/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Entry for the make.fun bounty "Crack 128 Big Numbers: Fastest Python Factorer":
factor up to 128 integers (each at most 2^62 - 1) into primes, fastest wins.

`main.py` reads the single `.in` file in `/input` and writes the matching
`.out` file in `/output`, one line of space-separated prime factors per input
number, in non-decreasing order.

Method: trial division by the primes below 1000, deterministic Miller-Rabin
for 64-bit integers, and Pollard's rho with Brent cycle search and batched
GCD. Duplicate inputs are cached. Standard library only, deterministic.
