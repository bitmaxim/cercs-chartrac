from ._anvil_designer import RegisterLocationComponentTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import CERCS_CharTrac.navigat
import CERCS_CharTrac.data_access
from datetime import date, datetime, timezone

class RegisterLocationComponent(RegisterLocationComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.dp_reg_date_time.date = datetime.now(timezone.utc)  # date.today()
    
  def button_save_click(self, **event_args):
    self.label_error_msg.visible = False
    error = self.sync_data()
    if error:
      self.label_error_msg.text = error
      self.label_error_msg.visible = True
      return
    
    CERCS_CharTrac.data_access.add_measurement(self.date, self.weight, self.rate)
    CERCS_CharTrac.navigat.go_home()
  
  def sync_data(self):
    if not self.text_box_rate.text:
      return "Empty Container Weight Required."
    
    if not self.text_box_weight.text:
      return "Weight is required."
    
    if not self.date_of_measurement.date:
      return "A measurement date is required."
    
    try:
      self.weight = int(self.text_box_weight.text)
      self.rate = int(self.text_box_rate.text)
      self.date = self.date_of_measurement.date
    except TypeError as te:
        return "Invalid Format: Could Not Convert Data."
      
    except Exception as x:
        return "Unknown Error {}".format(x)
    
    return None
    

  def file_loader_1_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    self.image_1.source = self.file_loader_1.file

  def geolocator_1_update_location(self, **event_args):
    """This method is called when the user's location is updated"""
    pass

  def rb_register_new_loc_clicked(self, **event_args):
    self.dd_locations.visible = False
    self.btn_select_location_cancel.visible = False
    self.lb_q_physically_there.visible = True
    self.rb_gps_yes.selected = False
    self.rb_gps_yes.visible = True
    self.rb_gps_no.selected = False
    self.rb_gps_no.visible = True
    self.btn_select_action_cancel.visible = False
    self.btn_gps_q_cancel.visible = True

  def btn_select_action_cancel_click(self, **event_args):
    CERCS_CharTrac.navigat.go_home()




