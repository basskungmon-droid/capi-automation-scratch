import ctypes
from pathlib import Path
lib = ctypes.CDLL(str(Path(__file__).resolve().with_name('_librounding.so')))
lib.lib_version.argtypes = [ctypes.c_char_p, ctypes.c_int]
lib.lib_version.restype = ctypes.c_int

def get_engine_tag():
    buf = ctypes.create_string_buffer(256)
    n = lib.lib_version(buf, 256)
    return buf.value[:n].decode('ascii', 'replace') if n >= 0 else None
