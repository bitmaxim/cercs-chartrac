from ._anvil_designer import CharcoalProductionComponentTemplate
from anvil import *
import anvil.server
import anvil.image
# import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
# import CERCS_CharTrac.navigat
from .. import navigat
# import CERCS_CharTrac.data_access
from .. import data_access
from datetime import date, datetime, timezone
from ..DEF_CP import DEF_CP
from .. import CTconfig

class CharcoalProductionComponent(CharcoalProductionComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    for i in range(10):
      self.cp_def.add_component(DEF_CP())
    def_list = self.cp_def.get_components()
    CTconfig.set_def(def_list)
    CTconfig.set_cpc(self)
    for i in range(10):
      # def_list[i].lb_project.text = f"{i}"
      def_list[i].visible = False
    CTconfig.UnHideMenu()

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

  

  
  


