from ._anvil_designer import RegisterComponentTemplate
from anvil import *
import anvil.server
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from .. import data_access

class RegisterComponent(RegisterComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # self.label_cicq.visible = True
    # self.rb_cic_yes.visible = True
    # self.rb_cic_no.visible = True
    self.tb_dev_key.text = ""
    self.tb_dev_key.visible = True
    self.label_coe.text = ""
    self.label_coe.visible = False
    self.tb_coe.text = ""
    self.tb_coe.visible = False
    self.label_coe_submit_msg.text = ""
    self.label_coe_submit_msg.visible = False
    self.label_prole.visible = False
    self.rb_ipb.visible = False
    self.rb_bpp.visible = False
    self.rb_ocepp.visible = False
    self.rb_acepp.visible = False
    self.rb_irpp.visible = False
    self.cb_oodc.visible = False
    self.rb_cic_yes.selected = False
    self.rb_cic_no.selected = False

  def rb_cic_yes_clicked(self, **event_args):
    if self.rb_cic_yes.selected == True:
      self.label_coe.text = "Enter Your CERCS Invitation Code Below"
      self.label_coe.visible = True
      self.tb_coe.text = " "
      self.tb_coe.visible = True
      self.btn_submit_coe.visible = True
      self.btn_cancel_coe.visible = True
      self.label_coe_submit_msg.text = ""
      self.label_coe_submit_msg.visible = False
      self.label_authorized_eam.text = ""
      self.label_authorized_eam.visible = False
      self.label_prole.visible = False
      self.rb_ipb.visible = False
      self.rb_bpp.visible = False
      self.rb_ocepp.visible = False
      self.rb_acepp.visible = False
      self.rb_irpp.visible = False

  def rb_cic_no_clicked(self, **event_args):
    if self.rb_cic_no.selected == True:
      self.label_coe.text = "Enter Your Email Address Below"
      self.label_coe.visible = True
      self.tb_coe.text = " "
      self.tb_coe.visible = True
      self.btn_submit_coe.visible = True
      self.btn_cancel_coe.visible = True
      self.label_coe_submit_msg.text = ""
      self.label_coe_submit_msg.visible = False
      self.label_prole.visible = False
      self.rb_ipb.visible = False
      self.rb_bpp.visible = False
      self.rb_ocepp.visible = False
      self.rb_acepp.visible = False
      self.rb_irpp.visible = False

  def btn_submit_coe_click(self, **event_args):
      self.label_coe_submit_msg.text = ""
      self.label_coe_submit_msg.visible = False
      coe = self.tb_coe.text.strip()
      coe_Is_Email = self.rb_cic_yes.selected == False
      if coe_Is_Email:
        if data_access.checkValidEmail(coe) == False:
          self.label_coe_submit_msg.text = "Invalid Email Address"
          self.label_coe_submit_msg.visible = True
          return
        else:
          self.label_cicq.visible = False
          self.rb_cic_yes.visible = False
          self.rb_cic_no.visible = False
          self.label_coe.text = ""
          self.label_coe.visible = False
          self.tb_coe.visible = False
          self.btn_submit_coe.visible = False
          self.btn_cancel_coe.visible = False
          self.label_coe_submit_msg.text = ""
          self.label_coe_submit_msg.visible = False
          self.label_authorized_eam.text = "Please enter your account details below:"
          self.label_authorized_eam.visible = True
      else:
        if len(coe.strip()) == 0:
          cic_row = None
        else:
          cic_row = anvil.server.call('lookup_cic',coe)
        if cic_row != None:
          self.label_cicq.visible = False
          self.rb_cic_yes.visible = False
          self.rb_cic_no.visible = False
          self.label_coe.text = ""
          self.label_coe.visible = False
          self.tb_coe.visible = False
          self.btn_submit_coe.visible = False
          self.btn_cancel_coe.visible = False
          self.label_coe_submit_msg.text = "Code Verified"
          self.label_coe_submit_msg.visible = True
          self.label_authorized_eam.text = "The following account details have been pre-authorized by a project or program principal:"
          self.label_authorized_eam.visible = True    
        else:
          self.label_coe_submit_msg.text = "Invalid CERCS Invitation Code"
          self.label_coe_submit_msg.visible = True
          return
      self.label_authorized_fnl.visible = True
      self.label_authorized_lnl.visible = True
      self.label_authorized_emaill.visible = True
      if coe_Is_Email:
        self.tb_fname.text = ''
        self.tb_lname.text = ''
        self.tb_email.text = coe
      else:
        self.tb_fname.text = cic_row['GranteeFN']
        self.tb_lname.text = cic_row['GranteeLN']
        self.tb_email.text = cic_row['GranteeEmail']
      self.label_accountq.visible = True
      self.btn_confirm_ne.visible = True
      self.btn_cancel_ne.visible = True
      self.tb_fname.visible = True
      self.tb_lname.visible = True
      self.tb_email.visible = True
 
  def btn_cancel_coe_click(self, **event_args):
    self.label_coe.text = ""
    self.label_coe.visible = False
    self.tb_coe.text = ""
    self.tb_coe.visible = False
    self.btn_submit_coe.visible = False
    self.btn_cancel_coe.visible = False
    self.label_coe_submit_msg.visible = False
    self.label_cicq.visible = True
    self.rb_cic_yes.visible = True
    self.rb_cic_yes.selected = False
    self.rb_cic_no.selected = False
    self.rb_cic_no.visible = True
       
  def btn_confirm_ne_click(self, **event_args):
    self.label_accountq.visible = False
    self.btn_confirm_ne.visible = False
    self.btn_cancel_ne.visible = False
    self.label_crpass.visible = True
    self.label_pw.visible = True
    self.tb_password.visible = True
    self.label_pw_retyped.visible = True
    self.tb_password_retyped.visible = True

  def btn_cancel_ne_click(self, **event_args):
    self.label_authorized_eam.visible = False
    self.label_authorized_fnl.visible = False
    self.label_authorized_lnl.visible = False
    self.label_authorized_emaill.visible = False

  def btn_submit_pw_click(self, **event_args):
    origpw = self.tb_password.text
    retypepw = self.tb_password_retyped.text
    if origpw.strip() != retypepw.strip():
      self.label_check_alink.text = "Passwords Do Not Match; Please Try Again"
      self.tb_password.text = ''
      self.tb_password_retyped = ''
    elif checkValidPW(origpw):
      if checkValidEmail(self.label_authorized_email.text):
        try:
          user = anvil.users.signup_with_email('azsunjss@hotmail.com','3dojiohgYYbjj%ebhg')
        except:
          self.label_check_alink.text = "Account Creation Error"
    else:
      self.label_check_alink.text = "Password Does Not Contain Required Characters"
      self.tb_password.text = ''
      self.tb_password_retyped = ''

  def tb_CERCSInvCode_pressed_enter(self, **event_args):
    self.label_cic_submit_msg.text = ""
    self.label_cic_submit_msg.visible = False
    cic = self.tb_CERCSInvCode.text  
    cic_row = anvil.server.call('lookup_cic',cic.strip())
    if cic_row != None:
      self.label_cicq.visible = False
      self.rb_cic_yes.visible = False
      self.rb_cic_no.visible = False
      self.label_cic_submit_msg.text = "Code Verified"
      self.button_submit_cic.visible = False
      self.button_cancel_cic.visible = False
      self.label_cic_submit_msg.visible = True
      self.tb_CERCSInvCode.visible = False
      self.label_authorized_eam.visible = True
      self.label_authorized_fnl.visible = True
      self.label_authorized_lnl.visible = True
      self.label_authorized_emaill.visible = True
      self.label_authorized_fn.text = ' ' + cic_row['GranteeFN']
      self.label_authorized_fn.visible = True
      self.label_authorized_ln.text = ' ' + cic_row['GranteeLN']
      self.label_authorized_ln.visible = True
      self.label_authorized_email.text = ' ' + cic_row['GranteeEmail']
      self.label_authorized_email.visible = True
      self.label_accountq.visible = True
      self.btn_yes.visible = True
      self.btn_no.visible = True
    else:
      self.label_cic_submit_msg.text = "Invalid Code"
      self.label_cic_submit_msg.visible = True
      self.tb_CERCSInvCode.text = ''
        

  def tb_dev_key_pressed_enter(self, **event_args):
    devKey = self.tb_dev_key.text
    self.tb_dev_key.text = ""
    if devKey.strip() == "jssjssjss":
      self.tb_dev_key.visible = False
      self.label_cicq.visible = True
      self.rb_cic_yes.visible = True
      self.rb_cic_no.visible = True

  def btn_cancel_pw_click(self, **event_args):
    """This method is called when the button is clicked"""
    pass

  




