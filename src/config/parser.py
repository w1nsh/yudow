from pathlib import Path
import tomllib

from src.config.main import Config
from src.config.templates import TemplatesConfig


class ConfigParser:
	def __init__(
		self,
		cdir: Path,
		base_odir: Path,
		encoding: str,
	) -> None:
		self._cdir = cdir
		self._base_odir = base_odir
		self._encoding = encoding


	def config(
		self,
		filename: str,
	) -> Config:
		config_path = self._cdir / filename
		if config_path.exists():
			config_toml = tomllib.loads(
				config_path.read_text(
					encoding=self._encoding,
				)
			)
		else:
			config_toml = dict()
		output_dir = Path(config_toml.get('output_dir', str(self._base_odir)))
		templates = config_toml.get('templates', dict())
		templates_episodes = templates.get('episodes', 'ep{EPISODE_NUMBER}')
		templates_dubbings = templates.get('dubbings', 'available dubbings - {ANIME_TITLE}')
		templates_metadata = templates.get('metadata', '{ANIME_TITLE}')
		templates_dirs = templates.get('dirs', '{ANIME_TITLE}')
		return Config(
			output_dir=output_dir,
			templates=TemplatesConfig(
				episodes=templates_episodes,
				metadata=templates_metadata,
				dubbings=templates_dubbings,
				dirs=templates_dirs,
			),
		)
