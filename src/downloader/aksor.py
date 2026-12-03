from pathlib import Path

import requests
import yt_dlp


class AksorDownloader:
	EPISODE_URL_PREFIX = 'https://player.aksor.tv/video/'
	EPISODE_API_URL_PREFIX = 'https://player.aksor.tv/api/video/'
	QUALITIES = [
		'q4k',
		'q2k',
		'q1080',
		'q720',
		'q480',
		'q360',
	]

	def __init__(
		self,
		odir: Path,
		file_extension: str,
	) -> None:
		self._odir = odir
		self._file_extension = file_extension


	def download(
		self,
		ep_url: str,
		filename: str,
		extension: str,
	) -> None:
		mpd_url = self._get_mpd_url(ep_url)
		full_out_path = str(self._odir / f'{filename}.{self._file_extension}')
		ydl_opts = {
			"format": "bestvideo+bestaudio/best",
			"outtmpl": full_out_path,
			"merge_output_format": extension,
			"http_headers": {
				"Origin": "https://player.aksor.tv",
				"Referer": "https://player.aksor.tv/",
			},
		}

		with yt_dlp.YoutubeDL(ydl_opts) as ydl:
			ydl.download([mpd_url])


	def _get_mpd_url(
		self,
		ep_url: str,
	) -> str:
		api_ep_url = self._get_api_ep_url(
			ep_id=self._get_ep_id(
				ep_url=ep_url,
			),
		)
		response = requests.get(
			api_ep_url,
		)
		response.raise_for_status()
		response_data = response.json()
		qualities = response_data['qualities']
		for quality in self.QUALITIES:
			mpd = qualities.get(quality, None)
			if mpd:
				return mpd



	def _get_api_ep_url(
		self,
		ep_id: str,
	) -> str:
		return self.EPISODE_API_URL_PREFIX + ep_id


	def _get_ep_id(
		self,
		ep_url: str,
	) -> str:
		return ep_url.removeprefix(self.EPISODE_URL_PREFIX)
