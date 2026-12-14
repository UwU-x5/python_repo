from astro_pi_orbit import ISS
iss = ISS()
print(iss.coordinates())
coordinates = str(iss.coordinates())
elevation = coordinates.partition("E elevation")[2].strip()
print(elevation) 