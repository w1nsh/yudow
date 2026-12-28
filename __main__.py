from pathlib import Path
import sys

from src.cli.main import CliApp


if getattr(sys, 'frozen', False):
	BASE_DIR = Path(sys.executable).parent
else:
	BASE_DIR = Path(__file__).parent
FILE_EXTENSION = 'mp4'
ENCODING = 'utf-8'

yudow = CliApp(
	base_dir=BASE_DIR,
	file_extension=FILE_EXTENSION,
	encoding=ENCODING,
)
yudow.setup()
yudow.main()

# © [Anton W1nsh](https://github.com/w1nsh) 2026
