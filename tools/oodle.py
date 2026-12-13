# -*- coding: utf-8 -*-
"""Oyunla gelen Oodle DLL'ini dogrudan cagiran ince sarmalayici."""
import ctypes, os

DLL = r"C:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\oo2core_5_win64.dll"
_d = ctypes.CDLL(DLL)
_dec = _d.OodleLZ_Decompress
_dec.restype = ctypes.c_longlong
_dec.argtypes = [ctypes.c_void_p, ctypes.c_longlong, ctypes.c_void_p, ctypes.c_longlong,
                 ctypes.c_int, ctypes.c_int, ctypes.c_int,
                 ctypes.c_void_p, ctypes.c_longlong, ctypes.c_void_p, ctypes.c_void_p,
                 ctypes.c_void_p, ctypes.c_longlong, ctypes.c_int]


def decompress(src, out_size):
    dst = ctypes.create_string_buffer(out_size)
    n = _dec(src, len(src), dst, out_size, 1, 0, 0, None, 0, None, None, None, 0, 3)
    if n <= 0:
        raise ValueError("Oodle cozemedi (donus=%d)" % n)
    return dst.raw[:n]
