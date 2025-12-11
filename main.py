from fractional import Fractional


def main():
    print("--- Fractional Class Demo ---")

    f1 = Fractional(1, 2)
    f2 = Fractional(3, 4)

    print(f"f1: {f1}")
    print(f"f2: {f2}")

    result_add = f1 + f2
    print(f"{f1} + {f2} = {result_add}")

    result_sub = f1 - f2
    print(f"{f1} - {f2} = {result_sub}")

    result_mul = f1 * f2
    print(f"{f1} * {f2} = {result_mul}")

    result_div = f1 / f2
    print(f"{f1} / {f2} = {result_div}")

    print("\n--- Comparison Tests ---")
    f_small = Fractional(1, 4)
    f_mid = Fractional(1, 2)
    f_big = Fractional(3, 4)
    f_mid_2 = Fractional(2, 4)

    print(f"{f_small} <  {f_mid} : {f_small < f_mid}  (Expected: True)")
    print(f"{f_big}   >  {f_mid} : {f_big > f_mid}    (Expected: True)")
    print(f"{f_mid}   <= {f_mid_2}: {f_mid <= f_mid_2} (Expected: True)")
    print(f"{f_mid}   >= {f_big} : {f_mid >= f_big}   (Expected: False)")
    print(f"{f_mid}   == {f_mid_2}: {f_mid == f_mid_2} (Expected: True)")


if __name__ == "__main__":
    main()
