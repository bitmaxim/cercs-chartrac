from ._anvil_designer import DEF_CPTemplate
from anvil import *
import anvil.server
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import date, datetime, timezone
from ..CTconfig import *

class DEF_CP(DEF_CPTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    
    # Any code you write here will run when the form opens.
    self.dp_dt.date = datetime.now(timezone.utc)

  def dd_ksn_change(self, **event_args):
    setLauncherLinkLabel(self.dd_ksn.selected_value, self.dd_ko.selected_value)

  def tabs_1_tab_click(self, tab_index, tab_title, **event_args):
    self.grid_configuration.visible = tab_title == "CONFIGURATION"
    self.grid_measurements.visible = tab_title == "MEASUREMENTS"
    self.grid_photos.visible = tab_title == "PHOTOS"

  def dd_ko_change(self, **event_args):
    setLauncherLinkLabel(self.dd_ksn.selected_value, self.dd_ko.selected_value)

  def fl_phkoc_change(self, file, **event_args):
    small_img = anvil.image.generate_thumbnail(self.fl_phkoc.file, 800)
    self.img_koic.source = small_img

  def fl_photo_cro_change(self, file, **event_args):
    small_img = anvil.image.generate_thumbnail(self.fl_photo_cro.file, 800)
    self.img_cro.source = small_img

  def fl_photo_wcos_change(self, file, **event_args):
    small_img = anvil.image.generate_thumbnail(self.fl_photo_wcos.file, 800)
    self.img_lwcos.source = small_img





