from ._anvil_designer import GPSComponentTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class GPSComponent(GPSComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.me_marker = None
  
  def geolocator_1_update_location (self, lat, lng, **event_args):
    # This method is called when the user's location is updated
    self.lat.text = lat
    self.lng.text = lng
    if not self.me_marker:
      self.me_marker = GoogleMap.Marker(position=GoogleMap.LatLng(lat,lng))
      self.map_1.add_component(self.me_marker)
    else:
      self.me_marker.position = GoogleMap.LatLng(lat,lng)
    
    self.map_1.center = self.me_marker.position
    self.map_1.zoom = 8