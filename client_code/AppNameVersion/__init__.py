from ._anvil_designer import AppNameVersionTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from .. import CTconfig

class AppNameVersion(AppNameVersionTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
    self.label_1.text = self.label_1.text + CTconfig.get_app_release_date()
    if CTconfig.is_g_version():
      self.label_1.text = self.label_1.text + " [LIMITED G VERSION]"
      self.label_1.foreground = "red"
    else:
      alert("FALSE g version")
      