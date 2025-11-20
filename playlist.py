playlist = {
	'title':'monsoon',
	'author':'Dhrumil',
	'songs':[
		{'title':'song1', 'artists':'x', 'duration':2.9},
		{'title':'song2', 'artists':'y', 'duration':3.0},
		{'title':'song3', 'artists':'z', 'duration':3.5},
	]
}

total = 0
for song in playlist['songs']:
	total += song['duration']
print(total)