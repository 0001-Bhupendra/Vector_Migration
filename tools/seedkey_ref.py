"""Reference implementation of the BCM security-access key calculation.

Literal port of the Python 2 code in Security_Access.tbx (AutomationDesk) and of
its CAPL counterpart F175_DiagCalcKey() in capl_library/F175_Diag.cin.
Used to unit-test the algorithm; not needed at run time.
"""

MASK = 0x2DCF57A9
ROUNDS = 0x4A + 0x23  # source: cnt = 0x4A; cnt = 0xFF if cnt > 0xDC else cnt + 0x23


def calc_key_source(seed_bytes):
    """Literal translation of the AutomationDesk block (64 bit register)."""
    calc = (seed_bytes[0] << 24) + (seed_bytes[1] << 16) + (seed_bytes[2] << 8) + seed_bytes[3]
    for _ in range(ROUNDS):
        flag = 1 if calc & 0x80000000 else 0
        calc = (calc << 1) & 0xFFFFFFFFFFFFFFFF
        if flag:
            calc ^= MASK
    return calc


def calc_key(seed):
    """Algorithm as implemented in CAPL: bit 31 test, 64 bit shift, lower 32 bits sent."""
    calc = seed & 0xFFFFFFFF
    for _ in range(ROUNDS):
        carry = (calc >> 31) & 1
        calc = (calc << 1) & 0xFFFFFFFFFFFFFFFF
        if carry:
            calc ^= MASK
    return calc & 0xFFFFFFFF


def key_bytes(key):
    return [(key >> 24) & 0xFF, (key >> 16) & 0xFF, (key >> 8) & 0xFF, key & 0xFF]
