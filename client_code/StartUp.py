import anvil.server  
import anvil.users
# import anvil.tables as tables
# import anvil.tables.query as q
# from anvil.tables import app_tables
from anvil import open_form, alert, set_default_error_handling, get_url_hash
import CTconfig

if __name__ == "__main__":
  set_default_error_handling(CTconfig.error_handler)
  CTconfig.check_cache()
  # if get_url_hash() == 'gversion':
    # open_form('MainForm')
    # CTconfig.set_g_version(True)
    # open_form('HomeFormGVersion')
  open_form('SplashComponent')