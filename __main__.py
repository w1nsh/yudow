from pathlib import Path

from src.cli.main import CliApp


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
