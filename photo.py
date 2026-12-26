import os
import shutil
import uuid

def save_photo(original_path):
  os.makedirs("uploads", exist_ok=True)
  new_name = uuid.uuid4().hex + ".jpg"
  shutil.copy(original_path, "uploads/" + new_name)
  return new_name

name = save_photo("test.jpg")
print(name)