"""Enable execution via `python -m student_analytics.cli` without RuntimeWarning."""

import sys

from student_analytics.cli.main import main

if __name__ == "__main__":
    sys.exit(main())
