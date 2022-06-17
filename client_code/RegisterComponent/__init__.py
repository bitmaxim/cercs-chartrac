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

class RegisterComponent(RegisterComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    self.label_cicq.visible = True
    self.rb_cic_yes.visible = True
    self.rb_cic_no.visible = True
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
      self.tb_CERCSInvCode.text = ""
      self.tb_CERCSInvCode.visible = True
      self.button_submit_cic.visible = True
      self.button_cancel_cic.visible = True
      self.label_prole.visible = False
      self.rb_ipb.visible = False
      self.rb_bpp.visible = False
      self.rb_ocepp.visible = False
      self.rb_acepp.visible = False
      self.rb_irpp.visible = False

  def rb_cic_no_clicked(self, **event_args):
    if self.rb_cic_no.selected == True:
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
      if cic.strip() == "g72kwxa14":
        self.label_cic_submit_msg.text = "Code Verified"
        self.label_cic_submit_msg.visible = True
        user = anvil.users.signup_with_email('azsunjss@hotmail.com','3dojiohgYYbjj%ebhg')
      else:
        self.label_cic_submit_msg.text = "Invalid Code"
        self.label_cic_submit_msg.visible = True
      