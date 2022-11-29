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
    # self.dp_dt.date = datetime.now(timezone.utc)
    self.lb_project_name.text = getCurrentProject()
    # self.dp_dt.enabled = False
    self.tb_ncw.enabled = False
    self.dd_at_location.selected_value = "YES"

  def dd_ksn_change(self, **event_args):
    x = self.dd_ko.selected_value
    if x:
      y = x[3:-1]
    else:
      y = None
    setLauncherLinkLabel(self.dd_ksn.selected_value, y)
    if not self.cb_paper_data.checked:
      self.dp_dt.enabled = True
      self.dp_dt.date = datetime.now(timezone.utc)
      self.dp_dt.enabled = False

  def tabs_1_tab_click(self, tab_index, tab_title, **event_args):
    self.grid_configuration.visible = tab_title == "CONFIGURATION"
    self.grid_measurements.visible = tab_title == "MEASUREMENTS"
    self.grid_photos.visible = tab_title == "PHOTOS"

  def dd_ko_change(self, **event_args):
    x = self.dd_ko.selected_value
    if x:
      y = x[3:-1]
    else:
      y = None
    setLauncherLinkLabel(self.dd_ksn.selected_value, y)

  def fl_phkoc_change(self, file, **event_args):
    small_img = anvil.image.generate_thumbnail(self.fl_phkoc.file, 800)
    self.img_koic.source = small_img

  def fl_photo_cro_change(self, file, **event_args):
    small_img = anvil.image.generate_thumbnail(self.fl_photo_cro.file, 800)
    self.img_cro.source = small_img

  def fl_photo_wcos_change(self, file, **event_args):
    small_img = anvil.image.generate_thumbnail(self.fl_photo_wcos.file, 800)
    self.img_lwcos.source = small_img

  def cb_paper_data_change(self, **event_args):
    if self.cb_paper_data.checked:
      self.dp_dt.enabled = True
      self.tb_ncw.enabled = True
    else:
      self.dp_dt.enabled = False
      self.tb_ncw.enabled = False

  def tb_lwcw_change(self, **event_args):
    if self.tb_ewcw.text == "":
      num1 = 0.0
    else:
      num1 = float(self.tb_ewcw.text)
    if self.tb_lwcw.text == "":
      num2 = 0.0
    else:
      num2 = float(self.tb_lwcw.text)
    num3 = round(num2 - num1, 3)
    self.tb_ncw.text = f"{num3:.3f}"
    setNums(num1, num2, num3)

  def tb_ewcw_change(self, **event_args):
    if self.tb_ewcw.text:
      num1 = float(self.tb_ewcw.text)
    else:
      num1 = 0.0
    if self.tb_lwcw.text:
      num2 = float(self.tb_lwcw.text)
    else:
      num2 = 0.0
    num3 = round(num2 - num1, 3)
    self.tb_ncw.text = f"{num3:.3f}"
    setNums(num1, num2, num3)


      






