from ._anvil_designer import CharcoalCollectionComponentTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from datetime import datetime, timezone
from .. import CTconfig
from ..QRScannerComponent import QRScannerComponent

class CharcoalCollectionComponent(CharcoalCollectionComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # self.repeating_panel_1.items = app_tables.signatures.search()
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
    line1 = self.tb_dc.text + "," + self.tb_route_hh.text + "," + self.tb_op_name.text + "," + self.tb_cs_id.text
    line2 = self.dd_bft.selected_value + "," + str(self.tb_charcoal_weight.text) + "," + str(self.tb_payment.text)
    line3 = " "
    anvil.server.call('add_char', line1, line2, line3)
    # self.signature_capture_1.clear()
    self.tb_route_hh.text = "R73 / H388"
    self.tb_op_name.text = "Laila Bibi"
    self.tb_cs_id.text = ""
    self.tb_charcoal_weight.text = "0"
    self.tb_payment.text = "0"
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

  def tb_charcoal_weight_change(self, **event_args):
    """This method is called when the text in this text box is edited"""
    self.tb_payment.text = str(float(self.tb_charcoal_weight.text) * 9)

