from ._anvil_designer import TransmitComponentTemplate
from anvil import *
import anvil.server
# import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import date, datetime, timezone
from .. import CTconfig
from .. import data_access

class TransmitComponent(TransmitComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.dp.date = datetime.now(timezone.utc)
    num1 = CTconfig.getNum1()
    num2 = CTconfig.getNum2()
    num3 = CTconfig.getNum3()
    self.num1.text = f"{num1}"
    self.num2.text = f"{num2}"
    self.num3.text = f"{num3}"

  def button_1_click(self, **event_args):
    data_access.add_measurement(self.dp, CTconfig.getNum1(), CTconfig.getNum2(), CTconfig.getNum3())
