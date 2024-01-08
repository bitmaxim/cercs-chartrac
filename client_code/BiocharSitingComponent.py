from ._anvil_designer import BiocharSitingComponentTemplate
from anvil import *
import anvil.server
# import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
# import CERCS_CharTrac.navigat
# import CERCS_CharTrac.data_access
from datetime import date, datetime, timezone
from anvil_extras.storage import local_storage
from anvil_extras.storage import indexed_db

class BiocharSitingComponent(BiocharSitingComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    # self.weight = 0
    # self.rate = 0
    # self.date = datetime.now(timezone.utc)
    # self.date_of_measurement.date = datetime.now(timezone.utc)  # date.today()
    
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
    """This method is called when a new file is loaded into this FileLoader"""
    s = f"The file's name is: {file.name}"
    local_storage['jss'] = s
    alert(s)
    print(f"{local_storage['jss']}")
    indexed_db['pic'] = file.get_bytes()
    print(f"The number of bytes in the file is: {file.length}")
    print(f"The file's content type is: {file.content_type}")
    print(f"The file's contents are: '{file.get_bytes()}'")
    self.image_1.source = self.file_loader_1.file

