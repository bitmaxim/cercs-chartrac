from ._anvil_designer import RegisterAssetComponentTemplate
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
# from .. import data_access
# from .. import navigat
from datetime import date, datetime, timezone

class RegisterAssetComponent(RegisterAssetComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    # self.weight = 0
    # self.rate = 0
    # self.date = datetime.now(timezone.utc)
    self.dd_asset_category.items = [(row['AssetCatName'], row) for row in app_tables.assetcategories.search(tables.order_by('AssetCatName'))]
    self.dd_asset_type.items = [(row['Name'], row) for row in app_tables.assettypes.search(tables.order_by('Name'))]
    self.dp_reg_date_time.date = datetime.now(timezone.utc)  # date.today()
    self.tb_cercs_asset_id.text = ""
    
  def btn_complete_click(self, **event_args):
    self.lb_error_msg.visible = False
    self.lb_error_msg.text = ""
    if self.dd_asset_category.selected_value == None:
      self.lb_error_msg.text = "Must Specify Asset Category"
    elif self.dd_asset_type.selected_value == None:
      self.lb_error_msg.text = "Must Specify Asset Type"
    elif len(self.tb_cercs_asset_id.text) > 0:
      if len(self.tb_memorable_name.text) < 1:
        self.lb_error_msg.text = "Must Specify Memorable Name"
      else:
        CERCS_CharTrac.navigat.go_home()
        return
    elif len(self.tb_memorable_name.text) < 1:
      self.lb_error_msg.text = "Must Specify Memorable Name"
    else:
      CERCS_CharTrac.navigat.go_home()
      return
    self.lb_error_msg.visible = True
      
    # error = self.sync_data()
    # if error:
    #   self.label_error_msg.text = error
    #   self.label_error_msg.visible = True
    #   return
    
    # CERCS_CharTrac.data_access.add_measurement(self.date, self.weight, self.rate)
    
  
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
      self.date = self.date_of_registration.date
    except TypeError as te:
        return "Invalid Format: Could Not Convert Data."
      
    except Exception as x:
        return "Unknown Error {}".format(x)
    
    return None
    

  def file_loader_1_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    self.image_1.source = self.file_loader_1.file
    
  def file_loader_2_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    self.image_2.source = self.file_loader_2.file

  def dd_asset_category_change(self, **event_args):
    if self.dd_asset_category.selected_value != None:
      cat_row = self.dd_asset_category.selected_value
      self.dd_asset_type.items = [(row['Name'], row) for row in app_tables.assettypes.search(tables.order_by('Name'),AssetCategory=cat_row)]
      self.dd_asset_type.visible = True
    else:
      self.dd_asset_type.visible = False
      self.lb_cercs_asset_id.visible = False
      self.tb_cercs_asset_id.visible = False
      self.lb_memorable_name.visible = False
      self.tb_memorable_name.visible = False
      # self.dd_asset_type.items = [(row['Name'], row) for row in app_tables.assettypes.search(tables.order_by('Name'))]
    self.lb_error_msg.text = ""
    self.lb_error_msg.visible = False

  def dd_asset_type_change(self, **event_args):
    if self.dd_asset_type.selected_value != None:
      self.lb_cercs_asset_id.visible = True
      self.tb_cercs_asset_id.visible = True
      self.lb_memorable_name.visible = True
      self.tb_memorable_name.visible = True
    else:
      self.lb_cercs_asset_id.visible = False
      self.tb_cercs_asset_id.visible = False
      self.lb_memorable_name.visible = False
      self.tb_memorable_name.visible = False
      # self.dd_asset_category.selected_value = self.dd_asset_type.selected_value['AssetCategory']
    
    self.lb_error_msg.text = ""
    self.lb_error_msg.visible = False
    
  def tb_cercs_asset_id_change(self, **event_args):
    if len(self.tb_cercs_asset_id.text) < 1:
      return
    
    
      

  def tb_memorable_name_change(self, **event_args):
    if len(self.tb_memorable_name.text) > 0:
      self.lb_error_msg.text = ""
      self.lb_error_msg.visible = False

  def btn_select_action_cancel_click(self, **event_args):
    CERCS_CharTrac.navigat.go_home()








