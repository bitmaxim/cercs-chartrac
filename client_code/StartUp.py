from anvil import open_form, alert, set_default_error_handling
from . import CTconfig

if __name__ == "__main__":
  set_default_error_handling(CTconfig.error_handler)
  open_form('AppMaintenanceForm')
  # open_form('HomeForm', "StartUpMode")