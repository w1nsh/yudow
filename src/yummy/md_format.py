from src.yummy.anime_metadata import AnimeMetadata, SeasonMetadata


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
