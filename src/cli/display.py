class CliDiplayer:
	def display_config(
		self,
		output_dir: str,
		templates_episodes: str,
		templates_metadata: str,
		templates_dubbings: str,
		templates_dirs: str,
	) -> None:
		print(
			'Current config.toml settings.\n'
			f'	output_dir: {output_dir}\n'
			'	templates:\n'
			f'		episodes: {templates_episodes}\n'
			f'		metadata: {templates_metadata}\n'
			f'		dubbings: {templates_dubbings}\n'
			f'		dirs: {templates_dirs}'
		)


	def display_dubbings(
		self,
		dubbings: list[str]
	) -> None:
		res = ''
		for dubbing in dubbings:
			res += f'"{dubbing}", '
		print(res[:-2])