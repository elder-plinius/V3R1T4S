"""Write an assignment in the compact MaxSAT Evaluation (2022 and later) form: 'v ' followed by one character per variable, 1 = true, 0 = false.
Usage: python3 convert.py IN.sol.xz OUT.sol.xz   (IN: 'v' and one signed literal per variable; Python standard library only)"""
import lzma, sys
t = lzma.open(sys.argv[1], 'rb').read().split(); assert t[0] == b'v'; n = len(t) - 1; b = bytearray(b'0' * n); seen = bytearray(n)
for s in t[1:]:
    x = int(s); v = abs(x); assert 1 <= v <= n and not seen[v - 1]; seen[v - 1] = 1
    if x > 0: b[v - 1] = 49
with lzma.open(sys.argv[2], 'wb', preset=9 | lzma.PRESET_EXTREME) as f: f.write(b'v ' + bytes(b) + b'\n')
