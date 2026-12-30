from pathlib import Path

from src.config.parser import ConfigParser
from src.config.writer import ConfigWriter
from src.config.main import Config, TemplatesConfig

from src.yummy.parser import YummyParser
from src.yummy.response.parser import ResponseParser
from src.yummy.response.filenames import ResponseFilenames

from src.yummy.dubbing_stats import DubbingStats

from src.yummy.md_format import metadata as metadata_format
from src.yummy.md_format import dubbings as dubbings_format

from src.downloader.aksor import AksorDownloader


class YuDow:
	PLACEHOLDERS = [
		'{ANIME_TITLE}',
		'{EPISODE_NUMBER}',
	]
	BASE_RDIR_ENDPOINT = 'responses'
	BASE_CDIR_ENDPOINT = 'config'
	BASE_ODIR_ENDPOINT = 'downloaded'
	CONFIG_FILENAME = 'config.toml'

	def __init__(
		self,
		base_dir: Path,
		file_extension: str,
		encoding: str,
	) -> None:
		self._base_rdir = base_dir / self.BASE_RDIR_ENDPOINT
		self._base_cdir = base_dir / self.BASE_CDIR_ENDPOINT
		self._base_odir = base_dir / self.BASE_ODIR_ENDPOINT
		self._file_extension = file_extension
		self._encoding = encoding

		self._cp = ConfigParser(
			cdir=self._base_cdir,
			base_odir=self._base_odir,
			encoding=self._encoding,
		)
		self._cw = ConfigWriter(
			cdir=self._base_cdir,
			encoding=self._encoding,
		)
		self._config = self._cp.config(self.CONFIG_FILENAME)

		self._yp = YummyParser(
			encoding=self._encoding,
			rdir=self._base_rdir,
		)
		self._yrp = ResponseParser(
			encoding=self._encoding,
			rdir=self._base_rdir,
		)


	def search_anime(
		self,
		query: str,
		limit: int,
	) -> list[tuple[str, int]]:
		method = ResponseFilenames.SEARCH
		self._yp.search(
			filename=method.value,
			query=query,
			limit=limit,
		)
		return self._yrp.get_animes(
			filename=method.value,
		)


	def load_anime(
		self,
		anime_id: int,
		metadata: bool,
	) -> None:
		method = ResponseFilenames.GET_ANIME
		self._yp.get_anime(
			filename=method.value,
			anime_id=anime_id,
		)
		if metadata:
			self._anime_metadata = self._yrp.load_anime_metadata(
				filename=method.value,
			)
		self._anime_download_data = self._yrp.load_anime_download_data(
			filename=method.value,
		)


	def load_dubbings_stats(
		self,
		anime_id: int | None = None,
	) -> None:
		if anime_id:
			self.load_anime(
				anime_id=anime_id,
				metadata=False,
			)
		self._dubbings_stats = []
		for ep_data in self._anime_download_data:
			for dub_data in ep_data.dubbings:
				views = 0
				for player_data in dub_data.players:
					views += player_data.views
				if dub_data.name not in [dubbing.name for dubbing in self._dubbings_stats]:
					self._dubbings_stats.append(
						DubbingStats(
							name=dub_data.name,
							views=views,
							episode_list={ep_data.number: True},
						)
					)
				else:
					for dubbing in self._dubbings_stats:
						if dubbing.name == dub_data.name:
							dubbing.views += views
							dubbing.episode_list[ep_data.number] = True
							break


	def download_anime(
		self,
		dubbing: str,
		player: str,
		start_episode: str | None = None,
		end_episode: str | None = None,
	) -> bool: # completed or no
		ad = AksorDownloader(
			odir=self._odir,
			file_extension=self._file_extension,
		)
		if not start_episode:
			start_episode = self._anime_download_data[0].number
		if not end_episode:
			end_episode = self._anime_download_data[-1].number
		range_started = False
		range_ended = False
		for ep in self._anime_download_data:
			if start_episode and start_episode == ep.number:
				range_started = True
			if range_started and not range_ended:
				for dub in ep.dubbings:
					if self._norm_str(dub.name) == self._norm_str(dubbing):
						for pl in dub.players:
							if self._norm_str(pl.name) == self._norm_str(player):
								try: # обработка отсутствия anime_title, из-за отсутствия self._anime_metadata
									filename = self._replace_placeholder(
										string=self._config.templates.episodes,
										anime_title=self._anime_metadata.title,
										episode_number=ep.number,
								)
								except AttributeError:
									print('Please, use -m flag with your last response.')
									return False
								if 'aksor' in self._norm_str(pl.name):
									ad.download(
										ep_url=pl.url,
										filename=filename,
									)
			if range_ended:
				break
			if end_episode and end_episode == ep.number:
				range_ended = True
		return True


	def download_metadata(
		self,
	) -> None:
		filename = self._replace_placeholder(
			string=self._config.templates.metadata,
			anime_title=self._anime_metadata.title,
		)
		metadata = metadata_format(
			anime_metadata=self._anime_metadata
		)
		filepath = self._odir / f'{filename}.md'
		filepath.write_text(
			metadata,
			encoding=self._encoding,
		)
		

	def save_dubbings_stats(
		self,
	) -> None:
		filename = self._replace_placeholder(
			string=self._config.templates.dubbings,
			anime_title=self._anime_metadata.title,
		)
		dubbings = dubbings_format(
			anime_download_data=self._anime_download_data,
			dubbings_stats=self._dubbings_stats,
		)
		filepath = self._odir / f'{filename}.md'
		filepath.write_text(
			dubbings,
			encoding=self._encoding,
		)


	def init_download(
		self,
	) -> bool: # completed or no
		try: # обработка отсутствия anime_title, из-за отсутствия self._anime_metadata
			anime_dir_name = self._replace_placeholder(
				string=self._config.templates.dirs,
				anime_title=self._anime_metadata.title,
			)
		except AttributeError:
			print('Please, use -m flag with your last response.')
			return False
		self._odir = self._config.output_dir / anime_dir_name
		self._odir.mkdir(parents=True, exist_ok=True)
		return True


	def get_config(
		self,
	) -> Config:
		return self._config


	def update_config(
		self,
		output_dir: Path,
		templates_episodes: str,
		templates_metadata: str,
		templates_dubbings: str,
		templates_dirs: str,
	) ->  None:
		self._config = Config(
			output_dir=output_dir,
			templates=TemplatesConfig(
				episodes=templates_episodes,
				metadata=templates_metadata,
				dubbings=templates_dubbings,
				dirs=templates_dirs,
			)
		)


	def write_config(
		self,
	) -> None:
		self._cw.write(
			config=self._config,
			filename=self.CONFIG_FILENAME,
		)


	def _norm_str(
		self,
		string: str,
	) -> str:
		return ''.join(string.lower().split())


	def _replace_placeholder(
		self,
		string: str,
		anime_title: str | None = None,
		episode_number: str | None = None,
	) -> str:
		WINDOWS_LOCKED_SYMBOLS = [
			'\\',
			'/',
			':',
			'?',
			'<',
			'>',
			'|',
		]
		CHAR = ' '
		for placeholder in self.PLACEHOLDERS:
			match placeholder:
				case '{ANIME_TITLE}':
					if anime_title:
						string = string.replace(placeholder, anime_title)
						wls_indexes = self._find_chars(
							string=string,
							chars=WINDOWS_LOCKED_SYMBOLS,
						)
						string = self._change_chars(
							string=string,
							indexes=wls_indexes,
							char=CHAR,
						)
				case '{EPISODE_NUMBER}':
					if episode_number:
						string = string.replace(placeholder, episode_number)
		return string


	def _find_chars(
		self,
		string: str,
		chars: list[str],
	) -> list[int]:
		return [i for i, letter in enumerate(string) if letter in chars]


	def _change_chars(
		self,
		string: str,
		indexes: list[int],
		char: str,
	) -> str:
		for i in indexes:
			string = string[:i] + char + string[i+1:]
		return string
	