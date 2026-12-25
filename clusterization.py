file_contents = []

def find_distance(c1, c2):
	return ((c1['x'] - c2['x']) ** 2 + (c1['y'] - c2['y']) ** 2) ** 0.5 

def find_cluster_center(cluster):
	mn = 10**100
	for p1 in cluster:
		sm = sum(abs(p1['E'] - p2['E']) for p2 in cluster)
		if sm < mn:
			mn = sm
			center = p1

	return center

def gen_signatures(cluster):
	ret = []
	for particle in cluster:
		if (particle['sign'] == 'II'):
			ret.append(particle)
	return ret

def read_data_to_global(filename):
	global file_contents
	fd = open(filename)
	data = fd.readlines()
	for i in data:
		line = i.replace(",",".").split()
		x,y,vx,vy,m = map(float, line[:5])
		sign = line[5]
		energy = 0.5 * m * (vx**2 + vy**2)
		linedata = {'x': x, 'y': y, 'vx': vx, 'vy': vy, 'm': m, 'sign': sign, 'E': energy}
		file_contents.append(linedata)

def clusterize_particles(unsplitted, R=2.0):
	# sort the particles by increasing energy
	sorted_particles = sorted(unsplitted, key=lambda x: x['E'])
	clusters = []
	current_cluster = [sorted_particles[0]]
	start_energy = sorted_particles[0]['E']
	for p in sorted_particles[1:]:
		if (p['E'] - start_energy <= R):
			current_cluster.append(p)
		else:
			clusters.append(current_cluster)
			current_cluster = [p]
			start_energy = p['E']
	if (current_cluster):
		clusters.append(current_cluster)

	return clusters

# print(file_contents[0], file_contents[1], sep = '\n')
read_data_to_global('blackmagic')
print(file_contents[0], file_contents[1], sep = '\n')
clusters = clusterize_particles(file_contents)
print(len(clusters))
centers = []

qmax = 0.0
for cluster in clusters:
	center  = find_cluster_center(cluster)
	# print(center)
	centers.append(center)

	signed = gen_signatures(cluster)
	print(len(signed))
	max_dist = 0.0

	for i in range(len(signed)):
		for j in range(i+1, len(signed)):
			d = find_distance(signed[i], signed[j])
			if (d > max_dist):
				max_dist = d
	if (max_dist > qmax):
		qmax = max_dist

qmax2 = max(center['E'] for center in centers)

print(int(qmax*10000), int(qmax2*10000))
