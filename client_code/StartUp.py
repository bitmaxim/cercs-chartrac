import anvil.server
from anvil import open_form, alert, set_default_error_handling
from . import CTconfig

if __name__ == "__main__":
  set_default_error_handling(CTconfig.error_handler)
  CTconfig.check_cache()
  CTconfig.set_maintenance_mode(False)    # False is normal setting
  CTconfig.set_db_integrity_flag(True)   # False is normal setting
  open_form('HomeForm', True)   # True is the normal setting, as it indicates the app is started in offline mode