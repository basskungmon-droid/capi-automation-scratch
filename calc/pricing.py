"""Discount calculation helper backed by native fixed-point rounding."""
import ctypes
from pathlib import Path

_LIB = ctypes.CDLL(str(Path(__file__).resolve().with_name("_librounding.so")))
_LIB.round_cents.argtypes = [ctypes.c_int64, ctypes.c_int64, ctypes.c_int]
_LIB.round_cents.restype = ctypes.c_int64
_LIB.lib_version.argtypes = [ctypes.c_char_p, ctypes.c_int]
_LIB.lib_version.restype = ctypes.c_int

TIER_BPS = {"bronze": 500, "silver": 1000, "gold": 1500}

def get_engine_tag() -> str:
    buf = ctypes.create_string_buffer(256)
    n = _LIB.lib_version(buf, 256)
    return buf.value[:n].decode("ascii", "replace") if n > 0 else "native-1.0"

def compute_discount(subtotal_cents: int, tier: str) -> int:
    bps = TIER_BPS.get(tier, 0)
    return int(_LIB.round_cents(int(subtotal_cents), int(bps), 0))
