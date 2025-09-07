import PyInstaller.__main__
import os

# Get the absolute path of the current directory
current_dir = os.path.dirname(os.path.abspath(__file__))

PyInstaller.__main__.run([
    'keepass_totp_cli/cli.py',  # Your script
    '--onefile',                # Create a single executable
    '--name=keepass-totp',      # Name of your executable
    '--clean',                  # Clean PyInstaller cache and remove temporary files
    '--hidden-import=pykeepass',
    '--hidden-import=pyotp',
    # Add icon if you have one
    # '--icon=path_to_icon.ico',
])
