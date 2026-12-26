# Copy entry.jpg to /output/entry.png without converting the image.
"""A wordless western high-noon standoff pits a robot vacuum against
one stubborn sock on a living-room rug.
"""

from pathlib import Path
from shutil import copyfile


source = Path(__file__).resolve().with_name("entry.jpg")
output = Path("/output/entry.png")
try:
    output.parent.mkdir(parents=True, exist_ok=True)
    copyfile(source, output)
except OSError as error:
    print(f"Copy failed: {error}")
else:
    print("Copied to /output/entry.png")
