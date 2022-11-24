from ._anvil_designer import OfflineTemplate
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

class Offline(OfflineTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def tb_dac_pressed_enter(self, **event_args):
    if CTconfig.checkdac(self.tb_dac.text):
      open_form("OfflineForm")
