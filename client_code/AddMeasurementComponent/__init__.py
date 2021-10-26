from ._anvil_designer import AddMeasurementComponentTemplate
from anvil import *

class AddMeasurementComponent(AddMeasurementComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.weight = 0
    self.rate = 0
    self.date = None
    
  def button_save_click(self, **event_args):
    self.label_error_msg.visible = False
    error = self.sync_data()
    if error:
      self.label_error_msg.text = error
      self.label_error_msg.visible = True
      return
    
    print("Would have saved the measurement: {} {} {}".format(self.weight, self.date, self.rate))
          
  def sync_data(self):
    return "THIS WILL ALWAYS FAIL"
