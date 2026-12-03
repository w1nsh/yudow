import argparse
from pathlib import Path

from src.app import YuDow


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
		...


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
		self._yudow.init_download()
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
		...


	def setup(
		self,
	) -> None:	
		# init parsers
		self.parser = argparse.ArgumentParser(prog='YuDow.')
		subparsers = self.parser.add_subparsers(
			title='Commands',
			description='Avaliable commands',
			dest='command',
			required=True,
			help='Avaliable commands',
		)
		parser_search = subparsers.add_parser(
			'search',
			help='Search anime by name',
		)
		parser_dubbings = subparsers.add_parser(
			'dubbings',
			help='Get anime dubbings list',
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
			help='query help',
		)
		parser_search.add_argument(
			'-l',
			'--limit',
			type=int,
			default=5,
			help='limit help',
		)

		# dubbings args
		parser_dubbings.add_argument(
			'anime_id',
			type=int,
			help='anime_id help',
		)
		parser_dubbings.add_argument(
			'-s',
			'--save',
			action='store_true',
			help='save help',
		)

		# download args
		parser_download.add_argument(
			'anime_id',
			type=int,
			help='anime_id help',
		)
		parser_download.add_argument(
			'dubbing',
			type=str,
			help='dubbing help',
		)
		parser_download.add_argument(
			'player',
			type=str,
			help='player help',
		)
		parser_download.add_argument(
			'-m',
			'--metadata',
			action='store_true',
			help='metadata help',
		)
		parser_download.add_argument(
			'-se',
			'--start_episode',
			type=str,
			help='start episode help',
		)
		parser_download.add_argument(
			'-ee',
			'--end_episode',
			type=str,
			help='end episode help',
		)

		# config args
		parser_config.add_argument(
			'-op',
			'--output_path',
			type=Path,
			help='output path help',
		)
		parser_config.add_argument(
			'-et',
			'--episode_template',
			type=str,
			help='episode template help',
		)
		parser_config.add_argument(
			'-mt',
			'--metadata_template',
			type=str,
			help='metadata template help',
		)
		parser_config.add_argument(
			'-dt',
			'--dir_template',
			type=str,
			help='dir template help',
		)
		parser_config.add_argument(
			'-dbt',
			'--dubbing_template',
			type=str,
			help='dubbing template help',
		)



	def main(
		self,
	) -> None:
		# argument parsing
		args = self.parser.parse_args()
		args.handler(args)
		print(args)
