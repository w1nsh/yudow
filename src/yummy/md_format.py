from src.yummy.anime_metadata import AnimeMetadata, SeasonMetadata
from src.yummy.dubbing_stats import DubbingStats
from src.yummy.episode_data import EpisodeData

def dubbings(
	anime_download_data: list[EpisodeData],
	dubbings_stats: list[DubbingStats],
) -> str:
	dubbings = (
		f'Available episodes: {_available_eps(anime_download_data)}\n\n\n'
		f'{_dubbings_stats(dubbings_stats)}'
	)
	return dubbings


def metadata(
	anime_metadata: AnimeMetadata,
) -> str:
	metadata = (
		f'\n![anime_poster](https://{anime_metadata.poster_url})\n\n'
		f'# {anime_metadata.title}.\n\n'
		f'**Genres:** {_genres(anime_metadata.genres)}\n\n'
		f'**Also know as:**\n{_other_titles(anime_metadata.other_titles)}\n\n'
		f'{anime_metadata.description}\n\n\n'
		f'**Type:** {anime_metadata.type}\n'
		f'**Views:** {_views(anime_metadata.views)}\n'
		f'**PG-Rating:** {anime_metadata.min_age}\n'
		f'**Original source:** {anime_metadata.original.capitalize()}\n'
		f'**Year:** {anime_metadata.year}, {_year_season(anime_metadata.season)}\n'
		f'**Season:** {anime_metadata.season}\n'
		f'**Duration:** {_duration(anime_metadata.duration)}\n'
		f'**Status:** {anime_metadata.anime_status.capitalize()}\n\n'
		f'**ID:** {anime_metadata.anime_id}\n\n'
		f'**Seasons:**\n{_seasons(anime_metadata.anime_seasons)}'
	)
	return metadata


def _dubbings_stats(
	dubbings_stats: list[DubbingStats],
) -> str:
	dubbings_str = ''
	for dubbing in dubbings_stats:
		dubbings_str += (
			f'"{_dubbing_name(dubbing)}"\n'
			f'    - Unvailable episodes: {_unavailable_pl_eps(dubbing)}\n'
			f'    - Views: {dubbing.views}\n\n'
		)
	return dubbings_str


def _dubbing_name(
	dubbing_stats: DubbingStats,
) -> str:
	return dubbing_stats.name.capitalize()


def _unavailable_pl_eps(
	dubbing_stats: DubbingStats,
) -> str:
	upe = ''
	for ep, is_avaliable in dubbing_stats.episode_list.items():
		if not is_avaliable:
			upe += f'{ep}, '
	return upe[:-2]
	
	


def _available_eps(
	anime_download_data: list[EpisodeData],
) -> str:
	se_str = anime_download_data[0].number
	se_str += ' - '
	se_str += anime_download_data[-1].number
	return se_str


def _seasons(
	anime_seasons: list[SeasonMetadata],
) -> str:
	seasons_str = ''
	for season in anime_seasons:
		seasons_str += (
			f'- {season.title}\n'
			f'    - **Info:** {season.info.capitalize()}\n'
			f'    - **Year:** {season.year}\n'
			f'    - **Status:** {season.anime_status.capitalize()}\n'
			f'    - **Type:** {season.type}\n'
			f'    - **Season:** {season.anime_season}\n'
			f'    - **ID:** {season.anime_id}\n'


		)
	return seasons_str


def _duration(
	duration: int,
) -> str:
	hours = duration // 60
	minutes = duration % 60
	if hours == 0:
		return f'{minutes}m'
	if minutes == 0:
		return f'{hours}h'
	return f'{hours}h {minutes}m'


def _year_season(
	season: int,
) -> str:
	match season:
		case 1:
			return 'Winter'
		case 2:
			return 'Spring'
		case 3:
			return 'Summer'
		case 4:
			return 'Fall'


def _views(
	views: int,
) -> str:
	return f'{views:,}'.replace(',', '.')


def _other_titles(
	other_titles: list[str],
) -> str:
	ot_str = ''
	for ot in other_titles:
		ot_str += f'- {ot}\n'
	return ot_str


def _genres(
	genres: list[str],
) -> str:
	genres_str = ''
	gernes_count = len(genres) - 1
	last = False
	for i, genre in enumerate(genres):
		if i == gernes_count:
			last = True
		genres_str += f'{genre.capitalize()}' + ('' if last else ', ')
	return genres_str
