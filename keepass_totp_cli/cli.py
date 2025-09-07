"""
Command-line interface for KeePass TOTP CLI
"""

import sys
import os
import argparse
from pykeepass import PyKeePass
import pyotp

def resource_path(filename):
    """
    Get absolute path to resource (works for script, PyInstaller onefile, and external files).
    """
    # 1. Check if file exists next to the EXE/script
    base_path = os.path.dirname(os.path.abspath(sys.argv[0]))
    candidate = os.path.join(base_path, filename)
    if os.path.exists(candidate):
        return candidate

    # 2. If running inside PyInstaller onefile, check _MEIPASS
    if hasattr(sys, "_MEIPASS"):
        candidate = os.path.join(sys._MEIPASS, filename)
        if os.path.exists(candidate):
            return candidate

    # 3. Fallback (script execution)
    return os.path.join(os.path.abspath("."), filename)

def get_totp_code_from_kdbx(kdbx_path, db_password, entries):
    """
    Generate TOTP code from a KeePass database entry.
    
    Args:
        kdbx_path (str): Path to the KeePass database file
        db_password (str): Master password for the database
        entries (str): Name of the account/service in KeePass entry
        
    Returns:
        On Success:
            str: Only the TOTP code is returned (6-digit code)
            
        On Failure:
            tuple: (None, status, message)
            - status: int - Error code (negative values)
            - message: str - Error description
            
        Error Codes:
            -1: Database access error (wrong password or invalid file)
            -2: Account not found in database
            -3: Invalid or missing TOTP setup for account
            -4: TOTP generation error
    """
    try:
        kp = PyKeePass(kdbx_path, password=db_password)
    except Exception as e:
        return None, -1, f"Failed to open database: {str(e)}"

    entry = kp.find_entries(title=entries, first=True)
    if not entry:
        return None, -2, f"Account '{entries}' not found in the database"

    otp_uri = entry.otp
    if not otp_uri or not otp_uri.startswith("otpauth://"):
        return None, -3, f"TOTP setup not found for account '{entries}'"

    try:
        totp = pyotp.parse_uri(otp_uri)
        code = totp.now()
        return code, 0, "Success"
    except Exception as e:
        return None, -4, f"Failed to generate TOTP: {str(e)}"

def main():
    parser = argparse.ArgumentParser(description='Generate TOTP codes from KeePass database entries')
    parser.add_argument('--entries', required=True,
                       help='Name of the account/service stored in KeePass (e.g., "GitHub", "Gmail")')
    parser.add_argument('--kdbx', required=True, 
                       help='Path to KeePass database file (.kdbx)')
    parser.add_argument('--password', required=True, 
                       help='Master password for the KeePass database')
    
    args = parser.parse_args()
    
    try:
        kdbx_path = resource_path(args.kdbx)
        code, status, message = get_totp_code_from_kdbx(kdbx_path, args.password, args.entries)
        if status == 0:
            print(code)
        else:
            print(f"Error {status}: {message}", file=sys.stderr)
            sys.exit(abs(status))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
