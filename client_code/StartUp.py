from anvil import open_form, alert, set_default_error_handling
from . import CTconfig

if __name__ == "__main__":
  set_default_error_handling(CTconfig.error_handler)
  CTconfig.set_app_release_id("2023.01.05")
  CTconfig.set_maintenance_mode(True)    # False is normal setting
  CTconfig.set_db_integrity_flag(True)   # False is normal setting
  open_form('HomeForm', True)