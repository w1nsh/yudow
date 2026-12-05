from pathlib import Path

from src.cli.main import CliApp


BASE_DIR = Path(__file__).parent
FILE_EXTENSION = 'mp4'
ENCODING = 'utf-8'

# URL = "https://player.aksor.tv/video/db83de7eed0e1b538994407399d24fc6"

# ad = AksorDownloader(
# 	odir=BASE_DIR / 'tests',
# )

# ad.download(
# 	URL,
# 	'dnld_tst',
# 	'mp4'
# )

yudow = CliApp(
	base_dir=BASE_DIR,
	file_extension=FILE_EXTENSION,
	encoding=ENCODING,
)
yudow.setup()
yudow.main()
