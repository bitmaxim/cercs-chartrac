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
from .. import navigat

class RegisterComponent(RegisterComponentTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    self.label_cicq.visible = True
    self.rb_cic_yes.visible = True
    self.rb_cic_no.visible = True
    self.btn_cancel_cq.visible = True
    self.tb_dev_key.text = ""
    self.tb_dev_key.visible = False
    self.label_coe.text = ""
    self.label_coe.visible = False
    self.tb_coe.text = ""
    self.tb_coe.visible = False
    self.label_coe_submit_msg.text = ""
    self.label_coe_submit_msg.visible = False
    # self.label_prole.visible = False
    self.rb_ipb.visible = False
    # self.rb_bpp.visible = False
    # self.rb_ocepp.visible = False
    # self.rb_acepp.visible = False
    # self.rb_irpp.visible = False
    # self.cb_oodc.visible = False
    self.rb_cic_yes.selected = False
    self.rb_cic_no.selected = False
    self.dd_country.items = [(row['CountryName'], row) for row in app_tables.countries.search(tables.order_by("CountryName"))]
    self.dd_state.items = [(row['StateName'], row) for row in app_tables.states.search(tables.order_by('StateName'))]
    self.dd_county.items = [(row['CountyName'], row) for row in app_tables.counties.search(tables.order_by('CountyName'))]


  def tb_dev_key_pressed_enter(self, **event_args):
    devKey = self.tb_dev_key.text
    self.tb_dev_key.text = ""
    if devKey.strip() == "uu":
      inv_email_address = "azsunjss@hotmail.com"
      # inv_email_address = "trebligmn@gmail.com"
      anvil.server.call('send_email', inv_email_address)
      # self.tb_dev_key.visible = False
      # self.label_cicq.visible = True
      # self.rb_cic_yes.visible = True
      # self.rb_cic_no.visible = True
      # self.btn_cancel_cq.visible = True
    
    
  def rb_cic_yes_clicked(self, **event_args):
    if self.rb_cic_yes.selected == True:
      self.lb_dev.visible = False
      self.lb_loc_heading.visible = False
      self.lb_country.visible = False
      self.dd_country.visible = False
      self.btn_cancel_cq.visible = False
      self.btn_cancel_country.visible = False
      self.label_coe.text = "Enter Your CERCS Invitation Code Below"
      self.label_coe.visible = True
      self.tb_coe.text = " "
      self.tb_coe.visible = True
      self.btn_submit_coe.visible = True
      self.btn_cancel_coe.visible = True
      self.label_cicq.visible = False
      self.rb_cic_yes.visible = False
      self.rb_cic_no.visible = False
      self.btn_cancel_cq.visible = False
      # self.label_coe_submit_msg.text = ""
      # self.label_coe_submit_msg.visible = False
      # self.label_authorized_eam.text = ""
      # self.label_authorized_eam.visible = False
      # self.label_prole.visible = False
      # self.rb_ipb.visible = False
      # self.rb_bpp.visible = False
      # self.rb_ocepp.visible = False
      # self.rb_acepp.visible = False
      # self.rb_irpp.visible = False
      # self.btn_cancel_cq.visible = False

  def rb_cic_no_clicked(self, **event_args):
    if self.rb_cic_no.selected == True:
      self.lb_dev.visible = True
      # self.label_coe.text = "Invitation-Only Registrations At This Time"
      # self.label_coe.foreground = '#F00'
      # self.label_coe.visible = False
      # self.tb_coe.text = ""
      # self.tb_coe.visible = False
      # self.btn_submit_coe.visible = False
      # self.btn_cancel_coe.visible = False
      # self.label_coe_submit_msg.text = ""
      # self.label_coe_submit_msg.visible = False
      # self.lb_loc_heading.visible = True
      # self.lb_country.visible = True
      # self.dd_country.visible = True
      # self.btn_cancel_cq.visible = False
      # self.btn_cancel_country.visible = True
      # self.label_cicq.visible = False
      # self.rb_cic_yes.visible = False
      # self.rb_cic_no.visible = False
      # self.btn_cancel_cq.visible = False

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
        elif anvil.server.call('lookup_accountemail', coe) != None:
          self.label_coe_submit_msg.text = "Email Address Already Registered To An Existing Account"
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
        self.label_authorized_po.visible = True
        self.tb_po.text = cic_row['GranteePO']['ProjectTitle']
        self.label_authorized_role.visible = True
        self.tb_role.text = cic_row['GranteeRole']['Role']
      self.label_accountq.visible = True
      self.btn_confirm_ne.visible = True
      self.btn_cancel_ne.visible = True
      self.tb_fname.visible = True
      self.tb_lname.visible = True
      self.tb_email.visible = True
      self.tb_po.visible = True
      self.tb_role.visible = True
 
  def btn_cancel_coe_click(self, **event_args):
    self.label_coe.text = ""
    self.label_coe.visible = False
    self.tb_coe.text = ""
    self.tb_coe.visible = False
    self.btn_submit_coe.visible = False
    self.btn_cancel_coe.visible = False
    self.label_coe_submit_msg.visible = False
    
    if self.rb_cic_yes.selected:
      self.label_cicq.visible = True
      self.rb_cic_yes.visible = True
      self.rb_cic_yes.selected = False
      self.rb_cic_no.selected = False
      self.rb_cic_no.visible = True
      self.btn_cancel_cq.visible = True
    else:
      self.tb_title.text = ""
      self.ta_desc.text = ""
      self.btn_cont_pdesc.visible = True
      self.btn_cancel_pdesc.visible = True
    
  def btn_confirm_ne_click(self, **event_args):
    fntext = self.tb_fname.text
    lntext = self.tb_lname.text
    if len(fntext.strip()) < 1:
      self.label_nm_err_msg.text = "First Name Is Missing"
      self.label_nm_err_msg.visible = True
      return
    if len(lntext.strip()) < 1:
      self.label_nm_err_msg.text = "Last Name Is Missing"
      self.label_nm_err_msg.visible = True
      return
    self.label_nm_err_msg.text = ""
    self.label_nm_err_msg.visible = False
    self.label_accountq.visible = False
    self.btn_confirm_ne.visible = False
    self.btn_cancel_ne.visible = False
    self.label_crpass.visible = True
    self.label_pw.visible = True
    self.tb_password.visible = True
    self.label_pw_retyped.visible = True
    self.tb_password_retyped.visible = True
    self.btn_submit_pw.visible = True
    self.btn_cancel_pw.visible = True
    
  def btn_cancel_ne_click(self, **event_args):
    self.label_nm_err_msg.text = ""
    self.label_nm_err_msg.visible = False
    self.label_authorized_eam.visible = False
    self.label_authorized_fnl.visible = False
    self.label_authorized_lnl.visible = False
    self.label_authorized_emaill.visible = False
    self.label_authorized_po.visible = False
    self.label_authorized_role.visible = False
    self.tb_fname.visible = False
    self.tb_lname.visible = False
    self.tb_email.visible = False
    self.tb_po.visible = False
    self.tb_role.visible = False
    self.label_coe_submit_msg.visible = False
    self.label_accountq.visible = False
    self.label_cicq.visible = True
    self.rb_cic_yes.visible = True
    self.rb_cic_no.visible = True
    self.btn_confirm_ne.visible = False
    self.btn_cancel_ne.visible = False
    self.rb_cic_yes.selected = False
    self.rb_cic_no.selected = False
    self.btn_cancel_cq.visible = True
  
  def btn_submit_pw_click(self, **event_args):
    origpw = self.tb_password.text
    retypepw = self.tb_password_retyped.text
    user = None
    if origpw.strip() != retypepw.strip():
      self.label_check_alink.text = "Passwords Do Not Match; Please Try Again"
    elif data_access.checkValidPW(origpw):
      if data_access.checkValidEmail(self.tb_email.text):
        ae_row = anvil.server.call('lookup_accountemail', self.tb_email.text)
        if ae_row != None:
          self.label_check_alink.text = "Email Address Already Registered To An Account"
          self.label_crpass.visible = False
          self.label_pw.visible = False
          self.tb_password.visible = False
          self.label_pw_retyped.visible = False
          self.tb_password_retyped.visible = False
          self.btn_submit_pw.visible = False
          self.btn_cancel_pw.visible = False
        else:
          try:
            user = anvil.users.signup_with_email(self.tb_email.text, origpw.strip())
            if user != None:
              self.label_check_alink.text = "Your account has been successfully created, and an activation link has been emailed to the account shown above."
            else:
              self.label_check_alink.text = "Account Creation Error"
          except:
            self.label_check_alink.text = "Account Creation Error - Exception"
            user = None
          if user != None:
            email = self.tb_email.text.strip()
            fname = self.tb_fname.text.strip()
            lname = self.tb_lname.text.strip()
            anvil.server.call('update_name', email, fname, lname)
            cic = self.tb_coe.text.strip()
            anvil.server.call('invalidate_cic', cic)
            # CREATE PROJECT
            # SET OWNER
            # SET OWNER ROLE
      else:
        self.label_check_alink.text = "Invalid Email Address.  Contact Project/Program Authority."
    else:
      self.label_check_alink.text = "Password Does Not Conform To Requirements"
    self.label_check_alink.visible = True
    if user != None:
      self.label_check_alink2.visible = True
      self.label_crpass.visible = False
      self.label_pw.visible = False
      self.tb_password.visible = False
      self.label_pw_retyped.visible = False
      self.tb_password_retyped.visible = False
      self.btn_submit_pw.visible = False
      self.btn_cancel_pw.visible = False
    else:
      self.tb_password.text = ''
      self.tb_password_retyped.text = ''


  def btn_cancel_pw_click(self, **event_args):
    self.label_crpass.visible = False
    self.label_pw.visible = False
    self.tb_password.visible = False
    self.label_pw_retyped.visible = False
    self.tb_password_retyped.visible = False
    self.btn_submit_pw.visible = False
    self.btn_cancel_pw.visible = False
    self.label_accountq.visible = True
    self.btn_confirm_ne.visible = True
    self.btn_cancel_ne.visible = True

  def dd_country_change(self, **event_args):
    if self.dd_country.selected_value == None:
      self.lb_city.visible = False
      self.tb_city.visible = False
      self.tb_city.text = ""
      self.lb_county.visible = False
      self.dd_county.visible = False
      self.dd_county.selected_value = None
      self.lb_state.visible = False
      self.dd_state.visible = False
      self.dd_state.selected_value = None
      self.btn_cont_loc.visible = False
      self.btn_cancel_loc.visible = False
      self.btn_cancel_county.visible = False
      self.btn_cancel_state.visible = False
    elif self.dd_country.selected_value['CountryCode'] == "USA":
      self.lb_city.visible = False
      self.tb_city.visible = False
      self.tb_city.text = ""
      self.lb_county.visible = False
      self.dd_county.visible = False
      self.dd_county.selected_value = None
      self.lb_state.visible = True
      self.dd_state.visible = True
      self.dd_state.selected_value = None
      self.btn_cont_loc.visible = False
      self.btn_cancel_loc.visible = False
      self.btn_cancel_cq.visible = False
      self.btn_cancel_country.visible = False
      self.btn_cancel_county.visible = False
      self.btn_cancel_state.visible = True
    elif self.dd_country.selected_value['CountryCode'] == "KEN":
      self.lb_city.visible = False
      self.tb_city.visible = False
      self.tb_city.text = ""
      self.lb_county.visible = True
      self.dd_county.visible = True
      self.dd_county.selected_value = None
      self.lb_state.visible = False
      self.dd_state.visible = False
      self.dd_state.selected_value = None
      self.btn_cont_loc.visible = False
      self.btn_cancel_loc.visible = False
      self.btn_cancel_cq.visible = False
      self.btn_cancel_country.visible = False
      self.btn_cancel_state.visible = False
      self.btn_cancel_county.visible = True
    else:
      self.lb_county.visible = False
      self.dd_county.visible = False
      self.dd_county.selected_value = None
      self.lb_state.visible = False
      self.dd_state.visible = False
      self.lb_city.visible = True
      self.tb_city.visible = True
      self.btn_cont_loc.visible = True
      self.btn_cancel_loc.visible = True
      self.btn_cancel_cq.visible = False
      self.btn_cancel_country.visible = False
      self.btn_cancel_state.visible = False
      self.btn_cancel_county.visible = False

  def dd_state_change(self, **event_args):
    if self.dd_state.selected_value != self.dd_state.placeholder:
      self.lb_city.visible = True
      self.tb_city.visible = True
    else:
      self.lb_city.visible = False
      self.tb_city.visible = False
    self.tb_city.text = ""
    self.btn_cancel_state.visible = False
    self.btn_cont_loc.visible = True
    self.btn_cancel_loc.visible = True
    
  def btn_cont_loc_click(self, **event_args):
    city = self.tb_city.text.strip()
    if len(city) < 1:
      self.label_coe.text = "Name of City Required"
      self.label_coe.foreground ="#F00"
      self.label_coe.bold = True
      self.label_coe.visible = True
    else:
      self.label_coe.text = ""
      self.label_coe.visible = False
      self.btn_cancel_loc.visible = False
      self.btn_cont_loc.visible = False
      self.lb_title.visible = True
      self.tb_title.visible = True
      self.lb_desc.visible = True
      self.ta_desc.visible = True
      self.btn_cont_pdesc.visible = True
      self.btn_cancel_pdesc.visible = True

  def btn_cont_pdesc_click(self, **event_args):
    title = self.tb_title.text.strip()
    desc = self.ta_desc.text.strip()
    if len(title) < 1:
      self.label_coe.text = "Title Required"
      self.label_coe.visible = True
    elif len(desc) < 1:
      self.label_coe.text = "Description Required"
      self.label_coe.visible = True
    else:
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
      self.btn_cont_pdesc.visible = False
      self.btn_cancel_pdesc.visible = False

  def btn_cancel_loc_click(self, **event_args):
      self.lb_city.visible = False
      self.tb_city.visible = False
      self.tb_city.text = ""
      
      self.dd_state.selected_value = None
      self.btn_cont_loc.visible = False
      self.btn_cancel_loc.visible = False
      
      if self.dd_country.selected_value['CountryCode'] != "USA":
        self.dd_country.selected_value = None
        self.btn_cancel_country.visible = True
      else:
        self.dd_state.selected_value = None
        self.btn_cancel_state.visible = True
      # self.lb_country.visible = False
      # self.dd_country.visible = False
      # self.dd_country.selected_value = None
      # self.rb_cic_no.selected = False
      # self.rb_cic_yes.selected = False
      # self.lb_loc_heading.visible = False
      # self.btn_cancel_cq.visible = True
      self.label_coe.text = ""
      self.label_coe.visible = False

  def btn_cancel_cq_click(self, **event_args):
    self.label_cicq.visible = False
    self.rb_cic_yes.selected = False
    self.rb_cic_yes.visible = False
    self.rb_cic_no.selected = False
    self.rb_cic_no.visible = False
    navigat.go_home()

  def btn_cancel_country_click(self, **event_args):
    self.lb_loc_heading.visible = False
    self.lb_country.visible = False
    self.dd_country.visible = False
    self.dd_country.selected_value = None
    self.btn_cancel_country.visible = False
    self.rb_cic_yes.selected = False
    self.rb_cic_no.selected = False
    self.btn_cancel_cq.visible = True
    self.label_cicq.visible = True
    self.rb_cic_yes.visible = True
    self.rb_cic_no.visible = True
    self.btn_cancel_cq.visible = True
    

  def btn_cancel_state_click(self, **event_args):
    self.lb_state.visible = False
    self.dd_state.visible = False
    self.dd_state.selected_value = None
    self.btn_cancel_state.visible = False
    self.btn_cancel_country.visible = True
    self.dd_country.selected_value = None

  def btn_cancel_pdesc_click(self, **event_args):
    self.lb_title.visible = False
    self.tb_title.text = ""
    self.tb_title.visible = False
    self.lb_desc.visible = False
    self.ta_desc.text = ""
    self.ta_desc.visible = False
    self.btn_cont_pdesc.visible = False
    self.btn_cancel_pdesc.visible = False
    # if self.dd_country.selected_value['CountryCode'] == "USA":
    self.btn_cont_loc.visible = True
    self.btn_cancel_loc.visible = True
    # else:
    #  self.btn_cancel_state.visible = True
    self.tb_city.text = ""
    #  self.btn_cancel_loc

  def dd_county_change(self, **event_args):
    """This method is called when an item is selected"""
    pass

  def btn_cancel_county_click(self, **event_args):
    """This method is called when the button is clicked"""
    pass




