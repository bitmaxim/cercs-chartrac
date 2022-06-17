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
    self.label_prole.visible = False
    self.rb_ipb.visible = False
    self.rb_bpp.visible = False
    self.rb_ocepp.visible = False
    self.rb_acepp.visible = False
    self.rb_irpp.visible = False
    self.rb_cic_yes.selected = False

  def rb_cic_yes_clicked(self, **event_args):
    if self.rb_cic_yes.selected == True:
      self.tb_CERCSInvCode.visible = True

