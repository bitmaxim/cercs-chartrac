from ._anvil_designer import BiomassConfiguratorComponentTemplate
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


class BiomassConfiguratorComponent(BiomassConfiguratorComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.dd_biomass_type.items = [(r['BiomassName'], r) for r in app_tables.biomasstypes.search(tables.order_by('BiomassName'))]
    self.dd_biomass_type.visible = False
    self.dd_select_saved.items = [(r['ConfigurationName'], r) for r in app_tables.biomassconfigurations.search(tables.order_by('ConfigurationName'))]
    self.dd_select_saved.visible = True
    self.Label_Biomass_Form_1.visible = False
    self.Percent_Biomass_Form_1.visible = False
    self.Label_Biomass_Form_2.visible = False
    self.Percent_Biomass_Form_2.visible = False
    self.Label_Biomass_Form_3.visible = False
    self.Percent_Biomass_Form_3.visible = False
    self.Label_Biomass_Form_4.visible = False
    self.Percent_Biomass_Form_4.visible = False
    self.Label_Biomass_Form_5.visible = False
    self.Percent_Biomass_Form_5.visible = False
    self.Label_Biomass_Form_6.visible = False
    self.Percent_Biomass_Form_6.visible = False
    self.Biomass_Image.visible = False
    self.File_Loader_Biomass_Image.visible = False
    self.button_save.visible = False
    self.button_cancel.visible = False  
 

  
  def sync_data(self):
    p1 = -1
    p2 = -1
    p3 = -1
    p4 = -1
    p5 = -1
    p6 = -1
    if self.Percent_Biomass_Form_1.text == None:
      p1 = 0
    if self.Percent_Biomass_Form_2.text == None:
      p2 = 0
    if self.Percent_Biomass_Form_3.text == None:
      p3 = 0
    if self.Percent_Biomass_Form_4.text == None:
      p4 = 0
    if self.Percent_Biomass_Form_5.text == None:
      p5 = 0
    if self.Percent_Biomass_Form_6.text == None:
      p6 = 0
    
    if type(self.Percent_Biomass_Form_1.text) is int:
      p1 = int(self.Percent_Biomass_Form_1.text)
      if p1 < 0 or p1 > 100:
        return "Percentage Not In Range 0 to 100: " + str(self.Percent_Biomass_Form_1.text)
    else:
        if p1 < 0:
          return "Entries Must Be Whole Numbers (Integers) In Range 0 to 100"
    if type(self.Percent_Biomass_Form_2.text) is int:
      p2 = int(self.Percent_Biomass_Form_2.text)
      if p2 < 0 or p2 > 100:
        return "Percentage Not In Range 0 to 100: " + str(self.Percent_Biomass_Form_2.text)
    else:
      if p2 < 0:
        return "Entries Must Be Whole Numbers (Integers) In Range 0 to 100"
    if type(self.Percent_Biomass_Form_3.text) is int:
      p3 = int(self.Percent_Biomass_Form_3.text)
      if p3 < 0 or p3 > 100:
        return "Percentage Not In Range 0 to 100: " + str(self.Percent_Biomass_Form_3.text)
    else:
      if p3 < 0:
        return "Entries Must Be Whole Numbers (Integers) In Range 0 to 100"
    if type(self.Percent_Biomass_Form_4.text) is int:
      p4 = int(self.Percent_Biomass_Form_4.text)
      if p4 < 0 or p4 > 100:
        return "Percentage Not In Range 0 to 100: " + str(self.Percent_Biomass_Form_4.text)
    else:
      if p4 < 0:
        return "Entries Must Be Whole Numbers (Integers) In Range 0 to 100"
   
    if type(self.Percent_Biomass_Form_5.text) is int:
      p5 = int(self.Percent_Biomass_Form_5.text)
      if p5 < 0 or p5 > 100:
        return "Percentage Not In Range 0 to 100: " + str(self.Percent_Biomass_Form_5.text)
    else:
      if p5 < 0:
        return "Entries Must Be Whole Numbers (Integers) In Range 0 to 100"
      
    if type(self.Percent_Biomass_Form_6.text) is int:
      p6 = int(self.Percent_Biomass_Form_6.text)
      if p6 < 0 or p6 > 100:
        return "Percentage Not In Range 0 to 100: " + str(self.Percent_Biomass_Form_6.text)
    else:
      if p6 < 0:
        return "Entries Must Be Whole Numbers (Integers) In Range 0 to 100"
      
    
    
    ptot = p1 + p2 + p3 + p4 + p5 + p6  
    if ptot > 100:
      return ('Total Cannot Be Greater Than 100%')
    if ptot > 0 and ptot < 100:
      return "Total Must Be 100"
    
    # if not self.text_box_weight.text:
    #   return "Weight is required."
    
    # if not self.date_of_measurement.date:
    #   return "A measurement date is required."
    
    # try:
    #   self.weight = int(self.text_box_weight.text)
    #   self.rate = int(self.text_box_rate.text)
    #   self.date = self.date_of_measurement.date
    # except TypeError as te:
    #     return "Invalid Format: Could Not Convert Data."
      
    # except Exception as x:
    #     return "Unknown Error {}".format(x)
    
    return None
    

  def File_Loader_Biomass_Image_change(self, file, **event_args):
    """This method is called when a new file is loaded into this FileLoader"""
    self.Biomass_Image.source = self.File_Loader_Biomass_Image.file

  def dd_biomass_type_change(self, **event_args):
    """This method is called when an item is selected"""
    if self.dd_biomass_type.selected_value['FORM1'] is not None:
      self.Label_Biomass_Form_1.text = self.dd_biomass_type.selected_value['FORM1']['FormType']
      self.Label_Biomass_Form_1.visible = True
      self.Percent_Biomass_Form_1.text = "Enter Percentage as Whole Number"
      self.Percent_Biomass_Form_1.visible = True
    else:
      self.Label_Biomass_Form_1.text = ""
      self.Label_Biomass_Form_1.visible = False
      self.Percent_Biomass_Form_1.visible = False
    if self.dd_biomass_type.selected_value['FORM2'] is not None:
      self.Label_Biomass_Form_2.text = self.dd_biomass_type.selected_value['FORM2']['FormType']
      self.Label_Biomass_Form_2.visible = True
      self.Percent_Biomass_Form_2.text = "Enter Percentage as Whole Number"
      self.Percent_Biomass_Form_2.visible = True
    else:
      self.Label_Biomass_Form_2.text = ""
      self.Label_Biomass_Form_2.visible = False
      self.Percent_Biomass_Form_2.visible = False
    if self.dd_biomass_type.selected_value['FORM3'] is not None:
      self.Label_Biomass_Form_3.text = self.dd_biomass_type.selected_value['FORM3']['FormType']
      self.Label_Biomass_Form_3.visible = True
      self.Percent_Biomass_Form_3.text = "Enter Percentage as Whole Number"
      self.Percent_Biomass_Form_3.visible = True
    else:
      self.Label_Biomass_Form_3.text = ""
      self.Label_Biomass_Form_3.visible = False
      self.Percent_Biomass_Form_3.visible = False
    if self.dd_biomass_type.selected_value['FORM4'] is not None:
      self.Label_Biomass_Form_4.text = self.dd_biomass_type.selected_value['FORM4']['FormType']
      self.Label_Biomass_Form_4.visible = True
      self.Percent_Biomass_Form_4.text = "Enter Percentage as Whole Number"
      self.Percent_Biomass_Form_4.visible = True
    else:
      self.Label_Biomass_Form_4.text = ""
      self.Label_Biomass_Form_4.visible = False
      self.Percent_Biomass_Form_4.visible = False
    if self.dd_biomass_type.selected_value['FORM5'] is not None:
      self.Label_Biomass_Form_5.text = self.dd_biomass_type.selected_value['FORM5']['FormType']
      self.Label_Biomass_Form_5.visible = True
      self.Percent_Biomass_Form_5.text = "Enter Percentage as Whole Number"
      self.Percent_Biomass_Form_5.visible = True
    else:
      self.Label_Biomass_Form_5.text = ""
      self.Label_Biomass_Form_5.visible = False
      self.Percent_Biomass_Form_5.visible = False
    if self.dd_biomass_type.selected_value['FORM6'] is not None:
      self.Label_Biomass_Form_6.text = self.dd_biomass_type.selected_value['FORM6']['FormType']
      self.Label_Biomass_Form_6.visible = True
      self.Percent_Biomass_Form_6.text = "Enter Percentage as Whole Number"
      self.Percent_Biomass_Form_6.visible = True
    else:
      self.Label_Biomass_Form_6.text = ""
      self.Label_Biomass_Form_6.visible = False
      self.Percent_Biomass_Form_6.visible = False
    self.button_save.visible = True
    self.button_cancel.visible = True

  def Percent_Biomass_Form_1_show(self, **event_args):
    """This method is called when the TextBox is shown on the screen"""
    pass

  def button_create_click(self, **event_args):
    """This method is called when the button is clicked"""
    self.button_create.visible = False
    self.label_or.visible = False
    self.dd_biomass_type.visible = True
    self.dd_select_saved.visible = False
    
  def button_edit_click(self, **event_args):
    """This method is called when the button is clicked"""
    self.button_create.visible = False
    self.button_edit.visible = False
    self.dd_biomass_type.visible = False
    self.dd_select_saved.visible = True

  def button_save_click(self, **event_args):
    self.label_error_msg.visible = False
    error = self.sync_data()
    if error:
      self.label_error_msg.text = error
      self.label_error_msg.visible = True
      return
    # CERCS_CharTrac.data_access.add_measurement(self.date, self.weight, self.rate)
    # CERCS_CharTrac.navigat.go_home()
  
  
  def button_cancel_click(self, **event_args):
    """This method is called when the button is clicked"""
    self.label_error_msg.visible = False
    self.dd_biomass_type.items = [(r['BiomassName'], r) for r in app_tables.biomasstypes.search(tables.order_by('BiomassName'))]
    self.dd_biomass_type.selected_value = None
    self.dd_biomass_type.visible = False
    self.dd_select_saved.visible = True
    self.label_or.visible = True
    self.Label_Biomass_Form_1.visible = False
    self.Percent_Biomass_Form_1.visible = False
    self.Label_Biomass_Form_2.visible = False
    self.Percent_Biomass_Form_2.visible = False
    self.Label_Biomass_Form_3.visible = False
    self.Percent_Biomass_Form_3.visible = False
    self.Label_Biomass_Form_4.visible = False
    self.Percent_Biomass_Form_4.visible = False
    self.Label_Biomass_Form_5.visible = False
    self.Percent_Biomass_Form_5.visible = False
    self.Label_Biomass_Form_6.visible = False
    self.Percent_Biomass_Form_6.visible = False
    self.Biomass_Image.visible = False
    self.File_Loader_Biomass_Image.visible = False
    self.button_create.visible = True
    self.button_save.visible = False
    self.button_cancel.visible = False

  def dd_select_saved_change(self, **event_args):
    """This method is called when an item is selected"""
    pass











