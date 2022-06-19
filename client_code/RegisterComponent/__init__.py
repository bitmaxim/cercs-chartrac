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
import CERCS_CharTrac.data_access

class RegisterComponent(RegisterComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # self.label_cicq.visible = True
    # self.rb_cic_yes.visible = True
    # self.rb_cic_no.visible = True
    self.tb_dev_key.text = ""
    self.tb_dev_key.visible = True
    self.tb_CERCSInvCode.visible = False
    self.label_cic_submit_msg.visible = False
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
      self.label_cic_entry.text = "Enter Your CERCS Invitation Code In The Box Below"
      self.tb_CERCSInvCode.placeholder = "Enter Code Here, Then Press Enter Key"
      self.tb_CERCSInvCode.text = ""
      self.label_cic_entry.visible = True
      self.tb_CERCSInvCode.visible = True
      self.button_submit_cic.visible = False
      self.button_cancel_cic.visible = False
      self.label_prole.visible = False
      self.rb_ipb.visible = False
      self.rb_bpp.visible = False
      self.rb_ocepp.visible = False
      self.rb_acepp.visible = False
      self.rb_irpp.visible = False

  def rb_cic_no_clicked(self, **event_args):
    if self.rb_cic_no.selected == True:
      self.label_cic_entry.text = "Enter Your Email Address In The Box Below"
      self.label_cic_entry.visible = True
      self.tb_CERCSInvCode.text = ""
      self.tb_CERCSInvCode.visible = False
      self.button_submit_cic.visible = False
      self.button_cancel_cic.visible = False
      self.label_cic_submit_msg.visible = False
      self.label_prole.visible = True
      self.rb_ipb.visible = True
      self.rb_bpp.visible = True
      self.rb_ocepp.visible = True
      self.rb_acepp.visible = True
      self.rb_irpp.visible = True

  def button_submit_cic_click(self, **event_args):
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
        
      
  def btn_yes_click(self, **event_args):
    self.label_accountq.visible = False
    self.btn_yes.visible = False
    self.btn_no.visible = False
    self.label_crpass.visible = True
    self.label_pw.visible = True
    self.tb_password.visible = True
    self.label_pw_retyped.visible = True
    self.tb_password_retyped.visible = True
    


  def button_cancel_cic_click(self, **event_args):
    self.tb_CERCSInvCode.text = ""
    self.tb_CERCSInvCode.visible = False
    self.button_submit_cic.visible = False
    self.button_cancel_cic.visible = False
    self.label_cic_submit_msg.visible = False
    self.label_cicq.visible = True
    self.rb_cic_yes.visible = True
    self.rb_cic_yes.selected = False
    self.rb_cic_no.selected = False
    self.rb_cic_no.visible = True

  def btn_no_click(self, **event_args):
    pass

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
  




