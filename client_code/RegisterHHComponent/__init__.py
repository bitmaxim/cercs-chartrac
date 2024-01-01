from ._anvil_designer import RegisterHHComponentTemplate
from anvil import *
import anvil.server
# import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime, timezone
from .. import CTconfig
from ..QRScannerComponent import QRScannerComponent

class RegisterHHComponent(RegisterHHComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.repeating_panel_1.items = app_tables.signatures.search()
    # Any code you write here will run when the form opens.
    # self.me_marker = None
    # home_form = CTconfig.get_home_form()
    # alert(home_form.idt)
    # if home_form.idt == "6":
    #   pass
    # elif home_form.idt == "13":
    #   self.lb_cc_name.text = "Leonie Hawkins"

  def geolocator_1_update_location (self, lat, lng, **event_args):
    # This method is called when the user's location is updated
    now = datetime.now(timezone.utc)
    # now = datetime.datetime.now()

    # self.curr_user.text = anvil.server.call('get_curr_user')
    self.logged_date.text = now.strftime("%Y-%m-%d")
    self.logged_time.text = now.strftime("%H:%M:%S")
    self.lat.text = lat
    self.lng.text = lng


  def lat_change(self, **event_args):
    self.geolocator_1_update_location(self.lat.text,self.lng.text)

  def lng_change(self, **event_args):
    self.geolocator_1_update_location(self.lat.text,self.lng.text)

  def btn_savesig_click(self, **event_args):
    """This method is called when the button is clicked"""
    line1 = self.tb_hh_id.text + "," + self.tb_cs_id.text + "," + self.dd_bft.selected_value 
    line2 = self.tb_op_id.text + "," + self.tb_op_fn.text + "," + self.tb_op_ln.text
    line3 = self.lat.text + "," + self.lng.text + "," + self.logged_date.text + "," + self.logged_time.text
    anvil.server.call('add_signature', line1, line2, line3, self.signature_capture_1.get_image())
    self.signature_capture_1.clear()
    self.tb_hh_id.text = ""
    self.tb_cs_id.text = ""
    self.tb_op_id.text = ""
    self.tb_op_fn.text = ""
    self.tb_op_ln.text = ""
    # self.name_box.text = ""
    self.repeating_panel_1.items = app_tables.signatures.search()

  def btn_clearsig_click(self, **event_args):
    self.signature_capture_1.clear()

  def tb_hh_id_focus(self, **event_args):
    self.tb_hh_id.text = self.q_rscanner_component_1.rcode

  def tb_cs_id_focus(self, **event_args):
    self.tb_cs_id.text = self.q_rscanner_component_1.rcode

  def tb_op_id_focus(self, **event_args):
    self.tb_op_id.text = self.q_rscanner_component_1.rcode


  





  

