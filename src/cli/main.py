import argparse
from pathlib import Path

from src.app import YuDow

from src.cli.display import CliDiplayer


class CliApp:
	def __init__(
		self,
		base_dir: Path,
		file_extension: str,
		encoding: str,
	) -> None:
		self._base_dir = base_dir
		self._file_extension = file_extension
		self._encoding = encoding
		self._yudow = YuDow(
			base_dir=self._base_dir,
			file_extension=self._file_extension,
			encoding=self._encoding,
		)
		self._cd = CliDiplayer()
	

	def search_argparse(
		self,
		args: argparse.Namespace,
	) -> None:
		query = getattr(args, 'query')
		limit = getattr(args, 'limit')
		animes = self._yudow.search_anime(
			query=query,
			limit=limit,
		)
		# display logic
		for i in animes:
			print(f'{i[0]}: {i[1]}')


	def dubbings_argparse(
		self,
		args: argparse.Namespace,
	) -> None:
		anime_id = getattr(args, 'anime_id')
		need_save = getattr(args, 'save')
		need_print = getattr(args, 'print')
		self._yudow.load_anime(
			anime_id=anime_id,
			metadata=True,
		)
		self._yudow.load_dubbings_stats()
		if need_save:
			self._yudow.init_download()
			self._yudow.save_dubbings_stats()

		# display logic
		if need_print:
			dubbings = [dub.name for dub in self._yudow._dubbings_stats]
			self._cd.display_dubbings(
				dubbings=dubbings,
			)


	def download_argparse(
		self,
		args: argparse.Namespace,
	) -> None:
		anime_id = getattr(args, 'anime_id')
		dubbing = getattr(args, 'dubbing')
		player = getattr(args, 'player')
		metadata = getattr(args, 'metadata')
		start_episode = getattr(args, 'start_episode')
		end_episode = getattr(args, 'end_episode')

		self._yudow.load_anime(
			anime_id=anime_id,
			metadata=metadata,
		)
		if not self._yudow.init_download(): # AttributeError
			return
		if metadata:
			self._yudow.download_metadata()
		self._yudow.download_anime(
			dubbing=dubbing,
			player=player,
			start_episode=start_episode,
			end_episode=end_episode,
		)


	def config_argparse(
		self,
		args: argparse.Namespace,
	) -> None:
		default_config = self._yudow.get_config()
		need_print = getattr(
			args,
			'print',
		)
		output_dir = getattr(
			args,
			'output_dir',
			None,
		)
		if not output_dir:
			output_dir = default_config.output_dir
		
		templates_episodes = getattr(
			args,
			'episodes_template',
			None,
		)
		if not templates_episodes:
			templates_episodes = default_config.templates.episodes
		
		templates_metadata = getattr(
			args,
			'metadata_template',
			None,
		)
		if not templates_metadata:
			templates_metadata = default_config.templates.metadata

		templates_dirs = getattr(
			args,
			'dirs_template',
			None,
		)
		if not templates_dirs:
			templates_dirs = default_config.templates.dirs

		templates_dubbings = getattr(
			args,
			'dubbings_template',
			None,
		)
		if not templates_dubbings:
			templates_dubbings = default_config.templates.dubbings

		self._yudow.update_config(
			output_dir=output_dir,
			templates_episodes=templates_episodes,
			templates_metadata=templates_metadata,
			templates_dubbings=templates_dubbings,
			templates_dirs=templates_dirs,
		)
		self._yudow.write_config()
		
		# display logic
		if need_print:
			self._cd.display_config(
				output_dir=str(output_dir),
				templates_episodes=templates_episodes,
				templates_metadata=templates_metadata,
				templates_dubbings=templates_dubbings,
				templates_dirs=templates_dirs,
			)


	def setup(
		self,
	) -> None:	
		# init parsers
		self.parser = argparse.ArgumentParser(prog='yudow')
		subparsers = self.parser.add_subparsers(
			title='Commands',
			description='Available commands',
			dest='command',
			required=True,
			help='Available commands',
		)
		parser_search = subparsers.add_parser(
			'search',
			help='Search anime by name',
		)
		parser_dubbings = subparsers.add_parser(
			'dubbings',
			help='Get anime dubbing list',
		)
		parser_download = subparsers.add_parser(
			'download',
			help='Download anime by id',
		)
		parser_config = subparsers.add_parser(
			'config',
			help='Edit app config',
		)

		# set parsers funcs
		parser_search.set_defaults(handler=self.search_argparse)
		parser_dubbings.set_defaults(handler=self.dubbings_argparse)
		parser_download.set_defaults(handler=self.download_argparse)
		parser_config.set_defaults(handler=self.config_argparse)

		# search args
		parser_search.add_argument(
			'query',
			type=str,
			help='Anime name for search him id',
		)
		parser_search.add_argument(
			'-l',
			'--limit',
			type=int,
			default=5,
			help='Set count of returned results',
		)

		# dubbings args
		parser_dubbings.add_argument(
			'anime_id',
			type=int,
			help='Anime id to get him dubbing list',
		)
		parser_dubbings.add_argument(
			'-s',
			'--save',
			action='store_true',
			help='Set need for save status. On usage - true',
		)
		parser_dubbings.add_argument(
			'-p',
			'--print',
			action='store_true',
			help='Set need for print dubbing list status. On usage - true',
		)

		# download args
		parser_download.add_argument(
			'anime_id',
			type=int,
			help='Anime id to download',
		)
		parser_download.add_argument(
			'dubbing',
			type=str,
			help='Dubbing name from dubbing list in which anime will be downloaded',
		)
		parser_download.add_argument(
			'player',
			type=str,
			help='Player name from which anime will be downloaded (now only "Плеер Aksor")',
		)
		parser_download.add_argument(
			'-m',
			'--metadata',
			action='store_true',
			help='Set need for save anime metadata status. On usage - true',
		)
		parser_download.add_argument(
			'-se',
			'--start_episode',
			type=str,
			help='Set episode by which start download. Inclusive',
		)
		parser_download.add_argument(
			'-ee',
			'--end_episode',
			type=str,
			help='Set episode by which end download. Inclusive',
		)

		# config args
		parser_config.add_argument(
			'-p',
			'--print',
			action='store_true',
			help='Set need for print application configuration status. On usage - true',
		)
		parser_config.add_argument(
			'-od',
			'--output_dir',
			type=Path,
			help='Change output_path parameter in config',
		)
		parser_config.add_argument(
			'-et',
			'--episodes_template',
			type=str,
			help='Change episodes (episodes name template) parameter in config',
		)
		parser_config.add_argument(
			'-mt',
			'--metadata_template',
			type=str,
			help='Change metadata (metadata name template) parameter in config',
		)
		parser_config.add_argument(
			'-dt',
			'--dirs_template',
			type=str,
			help='Change dirs (dirs name template) parameter in config',
		)
		parser_config.add_argument(
			'-dbt',
			'--dubbings_template',
			type=str,
			help='Change dubbings (dubbings name template) parameter in config',
		)



	def main(
		self,
	) -> None:
		# argument parsing
		args = self.parser.parse_args()
		args.handler(args)
