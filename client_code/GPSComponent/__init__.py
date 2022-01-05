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
from datetime import datetime, timezone

class GPSComponent(GPSComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.me_marker = None
  
  def geolocator_1_update_location (self, lat, lng, **event_args):
    # This method is called when the user's location is updated
    now = datetime.now(timezone.utc)
    # now = datetime.datetime.now()
    
    self.curr_user.text = anvil.server.call('get_curr_user')
    self.logged_date_textbox.text = now.strftime("%Y-%m-%d")
    self.logged_time_textbox.text = now.strftime("%H:%M:%S")
    self.lat.text = lat
    self.lng.text = lng
    if not self.me_marker:
      self.me_marker = GoogleMap.Marker(position=GoogleMap.LatLng(lat,lng))
      self.map_1.add_component(self.me_marker)
    else:
      self.me_marker.position = GoogleMap.LatLng(lat,lng)
    
    self.map_1.center = self.me_marker.position
    self.map_1.zoom = 8

  def lat_change(self, **event_args):
    self.geolocator_1_update_location(self.lat.text,self.lng.text)
    pass

  def lng_change(self, **event_args):
    """This method is called when the text in this text box is edited"""
    pass


