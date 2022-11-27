from ._anvil_designer import Form1Template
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

class Form1(Form1Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.dp_dt.date = datetime.now(timezone.utc)

  def dd_ksn_change(self, **event_args):
    setLauncherLinkLabel(self.dd_ksn.selected_value, self.dd_ko.selected_value)

  def tabs_1_tab_click(self, tab_index, tab_title, **event_args):
    if tab_title == "CONFIGURATION":
      self.lb_project.visible = True
      self.lb_project_name.visible = True
      self.lb_ksn.visible = True
      self.dd_ksn.visible = True
      self.lb_ko.visible = True
      self.dd_ko.visible = True
      self.lb_dt.visible = True
      self.dp_dt.visible = True
      self.lb_loc.visible = True
      self.dd_loc.visible = True
      self.lb_dc.visible = True
      self.dd_dc.visible = True
      self.lb_ploc.visible = True
      self.dd_ploc.visible = True
      self.lb_gps.visible = True
      self.tb_gps.visible = True
      self.lb_phkoc.visible = True
      self.fl_phkoc.visible = True
      self.lb_bt.visible = False
      self.dd_bt.visible = False
      self.lb_pwcw.visible = False
      self.tb_pwcw.visible = False
      self.lb_kg_pwcw.visible = False
      self.lb_note_pwcw.visible = False
      self.lb_cro.visible = False
      self.fl_photo_cro.visible = False
      self.lb_wcos.visible = False
      self.fl_photo_wcos.visible = False
      self.lb_lwcw.visible = False
      self.tb_lwcw.visible = False
      self.lb_kg_lwcw.visible = False
      self.lb_note_lwcw.visible = False
      self.lb_kg_ncw.visible = False
      self.tb_ncw.visible = False
      self.lb_kg_ncw.visible = False
      self.img_koic.visible = False
      self.img_cro.visible = False
      self.img_lwcos.visible = False
    elif tab_title == "MEASUREMENTS":
      self.lb_project.visible = False
      self.lb_project_name.visible = False
      self.lb_ksn.visible = False
      self.dd_ksn.visible = False
      self.lb_ko.visible = False
      self.dd_ko.visible = False
      self.lb_dt.visible = False
      self.dp_dt.visible = False
      self.lb_loc.visible = False
      self.dd_loc.visible = False
      self.lb_dc.visible = False
      self.dd_dc.visible = False
      self.lb_ploc.visible = False
      self.dd_ploc.visible = False
      self.lb_gps.visible = False
      self.tb_gps.visible = False
      self.lb_phkoc.visible = False
      self.fl_phkoc.visible = False
      self.lb_bt.visible = True
      self.dd_bt.visible = True
      self.lb_pwcw.visible = True
      self.tb_pwcw.visible = True
      self.lb_kg_pwcw.visible = True
      self.lb_note_pwcw.visible = True
      self.lb_cro.visible = True
      self.fl_photo_cro.visible = True
      self.lb_wcos.visible = True
      self.fl_photo_wcos.visible = True
      self.lb_lwcw.visible = True
      self.tb_lwcw.visible = True
      self.lb_kg_lwcw.visible = True
      self.lb_note_lwcw.visible = True
      self.lb_kg_ncw.visible = True
      self.tb_ncw.visible = True
      self.lb_kg_ncw.visible = True
      self.img_koic.visible = False
      self.img_cro.visible = False
      self.img_lwcos.visible = False
    else:
      self.lb_project.visible = False
      self.lb_project_name.visible = False
      self.lb_ksn.visible = False
      self.dd_ksn.visible = False
      self.lb_ko.visible = False
      self.dd_ko.visible = False
      self.lb_dt.visible = False
      self.dp_dt.visible = False
      self.lb_loc.visible = False
      self.dd_loc.visible = False
      self.lb_dc.visible = False
      self.dd_dc.visible = False
      self.lb_ploc.visible = False
      self.dd_ploc.visible = False
      self.lb_gps.visible = False
      self.tb_gps.visible = False
      self.lb_phkoc.visible = False
      self.fl_phkoc.visible = False
      self.lb_bt.visible = False
      self.dd_bt.visible = False
      self.lb_pwcw.visible = False
      self.tb_pwcw.visible = False
      self.lb_kg_pwcw.visible = False
      self.lb_note_pwcw.visible = False
      self.lb_cro.visible = False
      self.fl_photo_cro.visible = False
      self.lb_wcos.visible = False
      self.fl_photo_wcos.visible = False
      self.lb_lwcw.visible = False
      self.tb_lwcw.visible = False
      self.lb_kg_lwcw.visible = False
      self.lb_note_lwcw.visible = False
      self.lb_kg_ncw.visible = False
      self.tb_ncw.visible = False
      self.lb_kg_ncw.visible = False
      self.img_koic.visible = True
      self.img_cro.visible = True
      self.img_lwcos.visible = True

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





