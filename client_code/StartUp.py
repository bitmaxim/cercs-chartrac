import anvil.server
from anvil import open_form, alert, set_default_error_handling
from . import CTconfig

if __name__ == "__main__":
  set_default_error_handling(CTconfig.error_handler)
  CTconfig.check_cache()
  open_form('HomeForm')   # True is the normal setting, as it indicates the app is started in offline mode