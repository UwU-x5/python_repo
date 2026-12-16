from astro_pi_orbit import ISS
import reverse_geocoder as rg
from skyfield.api import loader
iss = ISS()
print(iss.coordinates())
coordinates = iss.at(ts.now()).subpoint() #coordinates of the ISS in string format
elevation = coordinates.partition("E elevation")[2].strip() # Extract elevation value
print(elevation) 
location = rg