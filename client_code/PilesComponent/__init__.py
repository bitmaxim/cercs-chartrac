from ._anvil_designer import PilesComponentTemplate
from anvil import *
import anvil.image
import anvil.server
# import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class PilesComponent(PilesComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
    self.rp_piles.items = app_tables.piles.search(tables.order_by("StakeDigits", ascending=True))

  def file_loader_1_change(self, file, **event_args):
    # self.image_4.source = file
    # app_tables.resolutions.add_row(Location="Alex Wafula & Others Group Farm", FileName=file.name, MediaObj=file)
    fn = file.name
    trimmed_img = anvil.image.generate_thumbnail(file, 1000)
    self.image_1.source = trimmed_img
    app_tables.resolutions.add_row(Location="Agano Self-Help Group Farm", FileName=fn, MediaObj=trimmed_img)

  def file_loader_2_change(self, file, **event_args):
    fn = file.name
    trimmed_img = anvil.image.generate_thumbnail(file, 1000)
    self.image_2.source = trimmed_img
    app_tables.resolutions.add_row(Location="Agano Self-Help Group Farm", FileName=fn, MediaObj=trimmed_img)
    
  def file_loader_3_change(self, file, **event_args):
    fn = file.name
    trimmed_img = anvil.image.generate_thumbnail(file, 1000)
    self.image_3.source = trimmed_img
    app_tables.resolutions.add_row(Location="Alex Wafula & Others Group Farm", FileName=fn, MediaObj=trimmed_img)

  def file_loader_4_change(self, file, **event_args):
    fn = file.name
    trimmed_img = anvil.image.generate_thumbnail(file, 1000)
    self.image_4.source = trimmed_img
    app_tables.resolutions.add_row(Location="Alex Wafula & Others Group Farm", FileName=fn, MediaObj=trimmed_img)