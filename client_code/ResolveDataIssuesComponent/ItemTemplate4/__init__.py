from ._anvil_designer import ItemTemplate4Template
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class ItemTemplate4(ItemTemplate4Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
    self.lb_location.text = self.item['OpLocation']['ShortName']
    self.lb_stake_digits.text = self.item['StakeDigits']
    self.date_pile_created.date = self.item['DateTimeCreated']

  def date_pile_created_change(self, **event_args):
    """This method is called when the selected date changes"""
    self.item['DateTimeCreated'] = self.date_pile_created.date
