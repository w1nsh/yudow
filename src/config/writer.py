from pathlib import Path

from src.config.main import Config


class ConfigWriter:
	def __init__(
		self,
		cdir: Path,
		encoding: str,
	) -> None:
		self._cdir = cdir
		self._encoding = encoding


	def write(
		self,
		config: Config,
		filename: str,
	) -> None:
		config_toml = (
			f'output_dir = \'{config.output_dir}\'\n'
			'[templates]\n'
			f'episodes = \'{config.templates.episodes}\'\n'
			f'dubbings = \'{config.templates.dubbings}\'\n'
			f'metadata = \'{config.templates.metadata}\'\n'
			f'dirs = \'{config.templates.dirs}\'\n'
		)
		(self._cdir / filename).write_text(
			data=config_toml,
			encoding=self._encoding,
			)
