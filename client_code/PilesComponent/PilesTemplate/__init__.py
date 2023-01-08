from ._anvil_designer import PilesTemplateTemplate
from anvil import *
import anvil.server
import anvil.image
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class PilesTemplate(PilesTemplateTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
    self.lb_location.text = self.item['OpLocation']['ShortName']
    self.lb_stake_digits.text = " " + self.item['StakeDigits']
    adjdatetime = self.item['DateTimeCreated']
    self.lb_date_create.text = adjdatetime.strftime("%a, %Y/%m/%d, %H:%M:%S UTC%z")
    self.date_pile_created.date = adjdatetime # self.item['DateTimeCreated']
    self.lb_lat_long.text = self.item['Latitude'] + ", " + self.item['Longitude']
    if self.item['Image']:
      self.img_stake_pile.visible = True
      self.img_stake_pile.source = self.item['Image']
    else:
      self.img_stake_pile.visible = False

  def date_pile_created_change(self, **event_args):
    """This method is called when the selected date changes"""
    self.item['DateTimeCreated'] = self.date_pile_created.date

  def link_edit_click(self, **event_args):
    """This method is called when the link is clicked"""
    alert("Editing Temporarily Disabled By CERCS Administrator")

  def link_delete_click(self, **event_args):
    """This method is called when the link is clicked"""
    alert("Deletion Temporarily Disabled By CERCS Administrator")

  def file_loader_1_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    if file:
      fn = file.name
      trimmed_img = anvil.image.generate_thumbnail(file, 1000)
      self.img_stake_pile.visible = True
      self.img_stake_pile.source = trimmed_img
      self.item['ImageName'] = fn
      self.item['Image'] = trimmed_img

  def img_stake_pile_mouse_down(self, x, y, button, **event_args):
    pass



