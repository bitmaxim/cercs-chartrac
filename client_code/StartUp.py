from anvil import open_form, alert, set_default_error_handling
from . import CTconfig

if __name__ == "__main__":
  set_default_error_handling(CTconfig.error_handler)
  CTconfig.set_maintenance_mode(True)
  # CTconfig.set_maintenance_mode(False)
  CTconfig.set_db_integrity_check_status(True)
  # CTconfig.set_db_integrity_check_status(False)
  CTconfig.set_app_version("2.0")
  open_form('HomeForm', True)