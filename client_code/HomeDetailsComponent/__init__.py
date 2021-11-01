from ._anvil_designer import HomeDetailsComponentTemplate
from anvil import *
import plotly.graph_objects as go
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import CTrac.data_access

class HomeDetailsComponent(HomeDetailsComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    measurements = CTrac.data_access.my_measurements()
    for m in measurements:
      print("{} {} {}".format(m['RecordDate'], m['WeightInPounds'], m["RestingHeartRate"]))