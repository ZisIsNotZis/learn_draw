"""Run the full shoulder crossing check on either side of the default chest turn."""
from pathlib import Path
import runpy
from unittest.mock import patch
from source.full import figure

test = Path(__file__).resolve().parent.parent/'2026-12-16-shoulder'/'contacts.py'
for delta in (-5,5):
    with patch.dict(figure.LAYOUT,turn=figure.LAYOUT['turn']+delta):
        print('turn',figure.LAYOUT['turn'])
        runpy.run_path(str(test))
