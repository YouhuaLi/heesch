from pathlib import Path
from heesch_verify import VerifyConfig, verify_witness

w = verify_witness(
    Path("submission/best.heesch").read_text(),
    VerifyConfig(max_span_sum=31, strict_claims=True)
)

print("Hc =", w.result.hc_verified)
print("Hh =", w.result.hh_verified)
print("Tiles =", w.result.patch_size)
print("Outer holes =", w.hc_corona.has_outer_holes)
print("Exact =", w.result.exact)
