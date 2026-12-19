"""Run the certificate scripts in order, sharing the Python and SymPy startup cost."""
from pathlib import Path
import runpy

CHECKS = (
    "verify_barrier.py",
    "verify_moment_model.py",
    "verify_cubic_compensation.py",
    "verify_mixed_fibre.py",
    "verify_inverse_support.py",
    "verify_euler_regularization.py",
    "verify_binary_cubic_kernel.py",
    "verify_cubic_contour_box.py",
    "verify_conditional_rows.py",
    "verify_mellin_annihilator.py",
    "verify_cubic_signed_budget.py",
    "verify_jacobi_detector.py",
    "verify_angular_signal.py",
    "verify_picard_factor.py",
    "verify_airy_trace.py",
)


if __name__ == "__main__":
    for name in CHECKS:
        path = Path(__file__).with_name(name)
        print(f"Checking {name}", flush=True)
        runpy.run_path(str(path), run_name="__main__")
