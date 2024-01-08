from ._anvil_designer import RegisterAssociateComponentTemplate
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

class RegisterAssociateComponent(RegisterAssociateComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    if CERCS_CharTrac.data_access.get_cur_user_project() == None:
      self.card_1.visible = False
    else:
      self.card_no_project.visible = False
      self.dd_select_operator.items = [(row['FirstName'] + " " + row['LastName'] + " [" + row['AssociateID'] + "]", row) for row in app_tables.associatesregistered.search(tables.order_by('LastName'), Project=CERCS_CharTrac.data_access.get_cur_user_project()['Project'])]
      self.dp_reg_date_time.date = datetime.now(timezone.utc)
    # date.today()
    # self.weight = 0
    # self.rate = 0
    # self.date = datetime.now(timezone.utc)
    # date.today()
    
  def btn_submit_click(self, **event_args):
    self.lb_error_msg.visible = False
    self.lb_error_msg.text = ""
    if self.dd_select_operator.items == None:
      return
    else:
      if self.rb_view_edit.selected == True:
        if len(self.tb_fn.text) < 1:
          self.lb_error_msg.text = "First Name Required"
          self.lb_error_msg.visible = True
        elif len(self.tb_ln.text) < 1:
          self.lb_error_msg.text = "Last Name Required"
          self.lb_error_msg.visible = True
        elif len(self.tb_associate_id.text) < 1:
          self.lb_error_msg.text = "Email Address or Unique ID Required"
          self.lb_error_msg.visible = True
        else:
          self.lb_fn.visible = False
          self.dd_select_associate.selected_value['FirstName'] = self.tb_fn.text 
          self.tb_fn.visible = False
          self.lb_ln.visible = False
          self.dd_select_associate.selected_value['LastName'] = self.tb_ln.text
          self.tb_ln.visible = False
          self.lb_associate_id.visible = False
          self.dd_select_associate.selected_value['AssociateID'] = self.tb_associate_id.text
          self.tb_associate_id.visible = False
          self.lb_reg_date_time.visible = False
          self.dd_select_associate.selected_value['DateRegistered'] = self.dp_reg_date_time.date
          self.dp_reg_date_time.visible = True# error = self.sync_data()
    # if error:
    #   self.label_error_msg.text = error
    #   self.label_error_msg.visible = True
    #   return
    
    # CERCS_CharTrac.data_access.add_measurement(self.date, self.weight, self.rate)
    # CERCS_CharTrac.navigat.go_home()
    if self.rb_register_new.selected == True:
      if len(self.tb_fn.text) < 1:
        self.lb_error_msg.text = "Must Enter First Name"
        self.lb_error_msg.visible = True
      elif len(self.tb_ln.text) < 1:
        self.lb_error_msg.text = "Must Enter Last Name"
        self.lb_error_msg.visible = True
      elif len(self.tb_email_unique_id.text) < 1:
        self.lb_error_msg.text = "Must Enter Email Address or Unique ID"
        self.lb_error_msg.visible = True
      else:
        now = datetime.now(timezone.utc)
        nowtext = now.strftime("%Y-%m-%d")
        error = CERCS_CharTrac.data_access.add_associate(self.tb_fn.text, self.tb_ln.text, self.tb_associate_id.text, nowtext)
        if error:
          self.lb_error_msg.text = error
          self.lb_error_msg.visible = True
        else:
          CERCS_CharTrac.navigat.go_home()
    elif self.rb_view_edit.selected == True:
      pass
    else:
      # must be delete
      pass
  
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

  def rb_register_new_clicked(self, **event_args):
    # Register New Operator
    self.rb_register_new.enabled = self.rb_register_new.selected
    self.rb_view_edit.enabled = self.rb_view_edit.selected
    self.rb_delete.enabled = self.rb_delete.selected
    self.btn_sa_cancel.visible = False
    self.dd_select_associate.visible = False
    self.btn_so_cancel.visible = False
    self.lb_rno_title.visible = True
    self.lb_explanation.visible = True
    self.lb_fn.visible = True
    self.tb_fn.visible = True
    self.lb_ln.visible = True
    self.tb_ln.visible = True
    self.lb_associate_id.visible = True
    self.tb_associate_id.visible = True
    self.lb_reg_date_time.visible = True
    self.dp_reg_date_time.visible = True
    self.dp_reg_date_time.date = datetime.now(timezone.utc)  # date.today()
    self.lb_error_msg.visible = False
    self.lb_error_msg.text = ""
    self.btn_submit.visible = True
    self.btn_cancel.visible = True

  def btn_sa_cancel_click(self, **event_args):
    CERCS_CharTrac.navigat.go_home()

  def rb_view_edit_clicked(self, **event_args):
    self.rb_register_new.enabled = self.rb_register_new.selected
    self.rb_view_edit.enabled = self.rb_view_edit.selected
    self.rb_delete.enabled = self.rb_delete.selected
    self.btn_sa_cancel.visible = False
    self.dd_select_associate.visible = True
    self.btn_so_cancel.visible = True
    
  def rb_delete_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    pass

  def btn_so_cancel_click(self, **event_args):
    """This method is called when the button is clicked"""
    pass

  def btn_cancel_click(self, **event_args):
    self.rb_register_new.enabled = True
    self.rb_register_new.selected = False
    self.rb_view_edit.enabled = True
    self.rb_view_edit.selected = False
    self.rb_delete.enabled = True
    self.rb_delete.selected = False
    self.btn_sa_cancel.visible = True
    self.dd_select_associate.visible = False
    self.btn_so_cancel.visible = False
    self.lb_rno_title.visible = False
    self.lb_explanation.visible = False
    self.lb_fn.visible = False
    self.tb_fn.visible = False
    self.tb_fn.text = ""
    self.lb_ln.visible = False
    self.tb_ln.visible = False
    self.tb_ln.text = ""
    self.lb_email_unique_id.visible = False
    self.tb_email_unique_id.visible = False
    self.tb_email_unique_id.text = ""
    self.lb_reg_date_time.visible = False
    self.dp_reg_date_time.visible = False
    # self.dp_reg_date_time.date = datetime.now(timezone.utc)  # date.today()
    self.lb_error_msg.visible = False
    self.lb_error_msg.text = ""
    self.btn_submit.visible = False
    self.btn_cancel.visible = False

  def dd_select_associate_change(self, **event_args):
    self.dd_select_associate.visible = False
    self.btn_so_cancel.visible = False
    self.btn_submit.visible = True
    self.btn_cancel.visible = True
    if self.dd_select_associate.items == None:
      self.tb_fn.text = ""
      self.tb_ln.text = ""
      self.tb_associate_id.text = ""
      self.dp_reg_date_time.date = datetime.now(timezone.utc)
    else:
      self.lb_fn.visible = True
      self.tb_fn.text = self.dd_select_associate.selected_value['FirstName']
      self.tb_fn.visible = True
      self.lb_ln.visible = True
      self.tb_ln.text = self.dd_select_associate.selected_value['LastName']
      self.tb_ln.visible = True
      self.lb_email_unique_id.visible = True
      self.tb_email_unique_id.text = self.dd_select_associate.selected_value['UniqueID']
      self.tb_email_unique_id.visible = True
      self.lb_reg_date_time.visible = True
      self.dp_reg_date_time.date = datetime.now(timezone.utc)
      self.dp_reg_date_time.visible = True
    
    
  def btn_return_to_home_click(self, **event_args):
    CERCS_CharTrac.navigat.go_home()



