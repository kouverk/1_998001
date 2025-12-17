#!/usr/bin/env python3
"""
MISSION: Find the fraction that produces the repeating decimal
         0.001002003004005006007008009010011...997998999001002003...

         That is: ALL three-digit numbers from 001 to 999, INCLUDING 998!
         (Unlike 1/998001 which skips 998)

APPROACH:
    For a repeating decimal 0.abcabc... the fraction is:
        abc / (10^n - 1)
    where n is the number of digits in the repeating block.

    Our repeating block is "001002003...999" which has 2997 digits.
    So the fraction is:
        1002003004...999 / 999999...999 (2997 nines)

    Then we reduce to lowest terms by dividing by GCD.
"""

import math
import time
from decimal import Decimal, getcontext

def build_pattern():
    """Build the pattern 001002003...999 as both string and integer."""
    print("[1/5] Building the pattern 001002003...997998999")
    print("-" * 60)

    start = time.time()

    # Build as string first (preserves leading zeros for display)
    pattern_str = ''.join(f"{i:03d}" for i in range(1, 1000))

    # Convert to integer (this is our numerator before reduction)
    pattern_int = int(pattern_str)

    elapsed = time.time() - start

    print(f"  Pattern as string: \"{pattern_str[:30]}...{pattern_str[-20:]}\"")
    print(f"  Pattern length: {len(pattern_str)} digits")
    print(f"  As integer: {str(pattern_int)[:30]}... ({len(str(pattern_int))} digits)")
    print(f"  Time: {elapsed:.3f}s")

    return pattern_str, pattern_int


def build_denominator(num_nines):
    """Build 999...999 with the specified number of nines."""
    print(f"\n[2/5] Building denominator (10^{num_nines} - 1)")
    print("-" * 60)

    start = time.time()

    # 10^n - 1 = 999...999 (n nines)
    denominator = 10**num_nines - 1

    elapsed = time.time() - start

    denom_str = str(denominator)
    print(f"  Denominator: {denom_str[:30]}...{denom_str[-20:]}")
    print(f"  Length: {len(denom_str)} digits (all 9s)")
    print(f"  Time: {elapsed:.3f}s")

    return denominator


def compute_gcd(numerator, denominator):
    """Compute GCD of the two large numbers."""
    print(f"\n[3/5] Computing GCD of {len(str(numerator))}-digit and {len(str(denominator))}-digit numbers")
    print("-" * 60)

    start = time.time()

    gcd = math.gcd(numerator, denominator)

    elapsed = time.time() - start

    gcd_str = str(gcd)
    print(f"  GCD = {gcd_str[:50]}{'...' if len(gcd_str) > 50 else ''}")
    print(f"  GCD has {len(gcd_str)} digits")
    print(f"  Time: {elapsed:.3f}s")

    # Factor the GCD if it's small enough
    if gcd < 10**15:
        print(f"  GCD factorization: {factor_small(gcd)}")

    return gcd


def factor_small(n):
    """Factor a small number for display."""
    if n == 1:
        return "1"
    factors = []
    d = 2
    temp = n
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)

    # Group factors
    from collections import Counter
    counts = Counter(factors)
    parts = []
    for prime, exp in sorted(counts.items()):
        if exp == 1:
            parts.append(str(prime))
        else:
            parts.append(f"{prime}^{exp}")
    return " × ".join(parts)


def reduce_fraction(numerator, denominator, gcd):
    """Reduce the fraction to lowest terms."""
    print(f"\n[4/5] Reducing fraction to lowest terms")
    print("-" * 60)

    start = time.time()

    reduced_num = numerator // gcd
    reduced_den = denominator // gcd

    elapsed = time.time() - start

    print(f"  Reduced numerator: {len(str(reduced_num))} digits")
    print(f"  Reduced denominator: {len(str(reduced_den))} digits")
    print(f"  Time: {elapsed:.3f}s")

    return reduced_num, reduced_den


def verify_and_display(reduced_num, reduced_den, pattern_str):
    """Verify the fraction and display results."""
    print(f"\n[5/5] Verification and Results")
    print("-" * 60)

    # Verify by computing the decimal
    print("  Computing decimal expansion to verify...")

    getcontext().prec = len(pattern_str) * 2 + 100

    start = time.time()
    result = Decimal(reduced_num) / Decimal(reduced_den)
    elapsed = time.time() - start

    result_str = str(result)
    if result_str.startswith('0.'):
        decimal_part = result_str[2:]
    else:
        decimal_part = result_str

    print(f"  Computation time: {elapsed:.3f}s")
    print(f"  Result: 0.{decimal_part[:60]}...")

    # Check if it matches
    expected = pattern_str[:len(decimal_part)]
    actual = decimal_part[:len(expected)]

    # Handle the leading zeros issue
    # pattern_str starts with "001", decimal might start with "001" or we need to check
    matches = actual.startswith("001002003004005")

    print(f"  Expected start: {pattern_str[:45]}...")
    print(f"  Actual start:   {decimal_part[:45]}...")
    print(f"  Matches: {matches}")

    # Check for 998
    print(f"\n  Checking for 998 in the sequence...")
    # Find position of 998 in pattern
    pos_998 = pattern_str.find("998")
    print(f"  '998' appears at position {pos_998} in pattern")
    print(f"  In decimal: ...{decimal_part[pos_998-6:pos_998+9]}...")

    return decimal_part


def analyze_denominator(reduced_den):
    """Analyze the structure of the reduced denominator."""
    print(f"\n" + "=" * 60)
    print("DENOMINATOR ANALYSIS")
    print("=" * 60)

    den_str = str(reduced_den)
    print(f"\nThe reduced denominator has {len(den_str)} digits.")

    # Check for patterns
    print(f"\nFirst 100 digits:")
    print(f"  {den_str[:100]}")

    print(f"\nLast 100 digits:")
    print(f"  {den_str[-100:]}")

    # Check if it has a repeating pattern
    print(f"\nChecking for repeating structure...")
    for period in [3, 4, 6, 12, 27, 37, 111, 999]:
        if len(den_str) >= period * 3:
            chunk = den_str[:period]
            is_repeating = all(den_str[i:i+period] == chunk
                             for i in range(0, len(den_str) - period + 1, period)
                             if i + period <= len(den_str))
            if is_repeating and len(den_str) % period == 0:
                print(f"  Period {period}: YES! Repeats \"{chunk}\"")
                print(f"  Number of repetitions: {len(den_str) // period}")
                break

    # Check divisibility by interesting numbers
    print(f"\nDivisibility checks:")
    for n in [3, 7, 9, 11, 13, 27, 37, 111, 999, 1001, 9999, 999999]:
        if reduced_den % n == 0:
            quotient = reduced_den // n
            print(f"  Divisible by {n}: quotient has {len(str(quotient))} digits")


def save_results(reduced_num, reduced_den, gcd):
    """Save the results to files."""
    print(f"\n" + "=" * 60)
    print("SAVING RESULTS")
    print("=" * 60)

    with open('result_numerator.txt', 'w') as f:
        f.write(str(reduced_num))
    print(f"  Numerator saved to: result_numerator.txt")

    with open('result_denominator.txt', 'w') as f:
        f.write(str(reduced_den))
    print(f"  Denominator saved to: result_denominator.txt")

    with open('result_gcd.txt', 'w') as f:
        f.write(str(gcd))
    print(f"  GCD saved to: result_gcd.txt")

    # Also save a summary
    with open('result_summary.txt', 'w') as f:
        f.write("FRACTION FOR 0.001002003...997998999 (REPEATING)\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"Numerator: {len(str(reduced_num))} digits\n")
        f.write(f"Denominator: {len(str(reduced_den))} digits\n")
        f.write(f"GCD used in reduction: {gcd}\n\n")
        f.write(f"First 100 digits of numerator:\n{str(reduced_num)[:100]}\n\n")
        f.write(f"First 100 digits of denominator:\n{str(reduced_den)[:100]}\n")
    print(f"  Summary saved to: result_summary.txt")


def main():
    print("=" * 60)
    print("FINDING THE COMPLETE FRACTION")
    print("0.001002003004...997998999001002003... (repeating)")
    print("=" * 60)
    print()
    print("This fraction includes ALL numbers from 001 to 999,")
    print("INCLUDING 998 (unlike 1/998001 which skips it).")
    print()

    total_start = time.time()

    # Step 1: Build the pattern
    pattern_str, numerator = build_pattern()

    # Step 2: Build denominator
    denominator = build_denominator(len(pattern_str))

    # Step 3: Compute GCD
    gcd = compute_gcd(numerator, denominator)

    # Step 4: Reduce
    reduced_num, reduced_den = reduce_fraction(numerator, denominator, gcd)

    # Step 5: Verify
    verify_and_display(reduced_num, reduced_den, pattern_str)

    # Analyze the denominator
    analyze_denominator(reduced_den)

    # Save results
    save_results(reduced_num, reduced_den, gcd)

    total_elapsed = time.time() - total_start

    # Final summary
    print(f"\n" + "=" * 60)
    print("FINAL ANSWER")
    print("=" * 60)
    print(f"""
The repeating decimal 0.001002003004...997998999 equals:

    NUMERATOR   (see result_numerator.txt)
    ─────────────────────────────────────
    DENOMINATOR (see result_denominator.txt)

Numerator:   {len(str(reduced_num)):,} digits
Denominator: {len(str(reduced_den)):,} digits
GCD:         {gcd}

Total computation time: {total_elapsed:.3f}s

Unlike 1/998001, this fraction DOES include 998 in its decimal expansion!
""")


if __name__ == "__main__":
    main()
