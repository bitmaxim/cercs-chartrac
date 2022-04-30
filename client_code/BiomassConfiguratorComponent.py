from ._anvil_designer import BiomassConfiguratorComponentTemplate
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

class BiomassConfiguratorComponent(BiomassConfiguratorComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.dd_biomass_type.items = [(r['BiomassName'], r) for r in app_tables.biomasstypes.search(tables.order_by('BiomassName'))]
  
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
    

  def File_Loader_Biomass_Image_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    self.Biomass_Image.source = self.File_Loader_Biomass_Image.file

  def dd_biomass_type_change(self, **event_args):
    """This method is called when an item is selected"""
    if self.dd_biomass_type.selected_value['FORM1'] is not None:
      self.Label_Biomass_Form_1.text = self.dd_biomass_type.selected_value['FORM1']['FormType']


