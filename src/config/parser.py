from pathlib import Path
import tomllib

from src.config.main import Config
from src.config.templates import TemplatesConfig


class ConfigParser:
	def __init__(
		self,
		cdir: Path,
		odir: Path,
		encoding: str,
	) -> None:
		self._cdir = cdir
		self._odir = odir
		self._encoding = encoding


	def config(
		self,
		filename: str,
	) -> Config:
		try:
			config_toml = tomllib.loads(
				(self._cdir / filename).read_text(
					encoding=self._encoding,
				)
			)
		except Exception:
			config_toml = dict()
		
		output_dir = Path(config_toml.get('output_dir', str(self._odir)))
		templates = config_toml.get('templates', dict())
		templates_episodes = templates.get('episodes', 'ep{episode_number}')
		templates_dubbings = templates.get('dubbings', 'avaliable dubbings: {anime_title}')
		templates_metadata = templates.get('metadata', '{anime_title}')
		templates_dir = templates.get('dir', '{anime_title}')
		
		return Config(
			output_dir=output_dir,
			templates=TemplatesConfig(
				episodes=templates_episodes,
				metadata=templates_metadata,
				dubbings=templates_dubbings,
				dir=templates_dir,
			),
		)
