from ._anvil_designer import HomeAnonComponentTemplate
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

class HomeAnonComponent(HomeAnonComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

  def btn_collect_click(self, **event_args):
    if CTconfig.is_dev_mode():
      t = TextBox(placeholder="")
      alert(content=t, title="Unauthorized Access")
      if not CTconfig.checkdac(t.text):
        return
    open_form("OfflineForm")

  def btn_connect_click(self, **event_args):
    user = anvil.users.login_with_form(show_signup_option=False,allow_cancel=True)
    if not user is None:
      if not user['is_restricted']:
        open_form("HomeForm")


