from ._anvil_designer import OfflineFormTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class OfflineForm(OfflineFormTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def link_connect_click(self, **event_args):
    if confirm("Does This Device Currently Have An Active Internet Connection?"):
      user = anvil.users.login_with_form(show_signup_option=False,allow_cancel=True)
      if not user is None:
        if not user['is_restricted']:
          open_form("HomeForm")

