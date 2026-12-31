"""Run with ``python -m posting_app`` or by starting this file directly."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from posting_app.server import main  # noqa: E402

if __name__ == "__main__":
    main()
