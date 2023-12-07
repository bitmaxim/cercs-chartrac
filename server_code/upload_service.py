import anvil.files
from anvil.files import data_files
import anvil.email
import anvil.secrets
import anvil.facebook.auth
import anvil.google.auth, anvil.google.drive, anvil.google.mail
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server

# This is a server module. It runs on the Anvil server,
# rather than in the user's browser.
#
# To allow anvil.server.call() to call functions here, we mark
# them with @anvil.server.callable.
# Here is an example - you can replace it with your own:
#
# @anvil.server.callable
# def say_hello(name):
#   print("Hello, " + name + "!")
#   return 42
#
# from PIL import Image
import io

@anvil.server.callable
def img_media_resize(file):
  # Convert the 'file' Media object into a Pillow Image
  img = Image.open(io.BytesIO(file.get_bytes()))
  
  # Resize the image to the required size
  img = img.resize((800,600))
  
  # Convert the Pillow Image into an Anvil Media object and return it
  bs = io.BytesIO()
  img.save(bs, format="JPEG")
  return anvil.BlobMedia("image/jpeg", bs.getvalue(), name=name)
