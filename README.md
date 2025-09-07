# KeePass TOTP CLI 🔐

A command-line tool to generate TOTP (Time-based One-Time Password) codes directly from your KeePass database entries. This tool makes it easy to get 2FA codes without opening your KeePass database GUI.

[![Python](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## ✨ Features

- 🚀 Generate TOTP codes directly from KeePass database entries
- 🔒 Secure password handling
- 🎯 Simple and straightforward CLI interface
- ⚡ Fast and lightweight
- 🛡️ Comprehensive error handling with status codes
- 📁 Supports both relative and absolute paths for database files

## 🚀 Installation

### Option 1: Using the Executable (Recommended for End Users)

### Windows
1. Download `keepass-totp.exe`
2. Run from command prompt or PowerShell

### Linux and MacOS
1. Download `keepass-totp`
2. Make executable: `chmod +x keepass-totp`
3. Run from terminal

### Option 2: From Source (For Developers)

1. Clone this repository:
```bash
git clone <your-repo-url>
cd keepass-totp-cli
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Build the executable:
```bash
python build.py
```
The executable will be created in the `dist` folder.

## 📋 Requirements

### For End Users (Using Executable)
- Windows or Linux operating system
- KeePass database (.kdbx file) with TOTP entries
- No Python installation required!

#### Windows Users
- Download `keepass-totp.exe`
- Run directly from command prompt or PowerShell

#### Linux Users
- Download `keepass-totp`
- Make it executable: `chmod +x keepass-totp`
- Run from terminal

### For Developers (Building from Source)
- Python 3.6 or higher
- KeePass database (.kdbx file) with TOTP entries
- Required Python packages (automatically installed via requirements.txt):
  - `pykeepass`: For reading KeePass databases
  - `pyotp`: For generating TOTP codes
  - `pyinstaller`: For building the executable

## 🎮 Usage

### Basic Command Format

#### Using the Executable:

Windows:
```cmd
keepass-totp.exe --kdbx "path/to/database.kdbx" --password "your-password" --entries "entry-name"
```

Linux:
```bash
./keepass-totp --kdbx "path/to/database.kdbx" --password "your-password" --entries "entry-name"
```

#### Using Python Source:
```bash
python -m keepass_totp_cli.cli --kdbx "path/to/database.kdbx" --password "your-password" --entries "entry-name"
```

### Examples

1. Generate TOTP for GitHub entry using executable:
```bash
keepass-totp.exe --kdbx "secrets.kdbx" --password "masterpass" --entries "GitHub"
```

2. Using a database in a different directory:
```bash
keepass-totp.exe --kdbx "C:/path/to/database.kdbx" --password "masterpass" --entries "Gmail"
```

3. Using as a plugin in other systems:

Windows:
```cmd
"C:\path\to\keepass-totp.exe" --kdbx "%USERPROFILE%\Documents\database.kdbx" --password "masterpass" --entries "ServiceName"
```

Linux:
```bash
"/path/to/keepass-totp" --kdbx "$HOME/Documents/database.kdbx" --password "masterpass" --entries "ServiceName"
```

### Using in Java Applications
```java
// Simple method to get TOTP code
public String getTOTPCode(String kdbxPath, String password, String entry) {
    try {
        ProcessBuilder pb = new ProcessBuilder(
            "keepass-totp.exe",  // Use "keepass-totp" for Linux
            "--kdbx", kdbxPath,
            "--password", password,
            "--entries", entry
        );
        
        Process process = pb.start();
        BufferedReader reader = new BufferedReader(
            new InputStreamReader(process.getInputStream())
        );
        
        return reader.readLine();  // Returns the TOTP code
    } catch (Exception e) {
        throw new RuntimeException("Failed to generate TOTP code", e);
    }
}

// Example usage
String totp = getTOTPCode(
    "C:/path/to/database.kdbx",
    "your-password",
    "GitHub"
);
```

## 📝 Command Line Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--entries` | Yes | Name of the entry in KeePass (e.g., "GitHub", "Gmail") |
| `--kdbx` | Yes | Path to your KeePass database file (.kdbx) |
| `--password` | Yes | Master password for your KeePass database |

## 🎯 Return Values

The script provides detailed status codes for different scenarios:

| Status Code | Description |
|-------------|-------------|
| 0 | Success - Returns TOTP code |
| -1 | Database access error (wrong password/invalid file) |
| -2 | Account not found in database |
| -3 | Invalid or missing TOTP setup |
| -4 | TOTP generation error |

## 🔧 Setting Up TOTP in KeePass

1. Open your KeePass database in KeePass client
2. Select or create an entry for your account
3. In the entry's TOTP field, add the TOTP URI (starts with "otpauth://")
   - You can usually get this URI when setting up 2FA
   - Or scan the QR code with a QR code reader to get the URI

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Submit a pull request

## 🔒 Security Considerations

- Avoid using the password in command line arguments in production environments
- Keep your KeePass database in a secure location
- Regularly backup your KeePass database
- Consider using environment variables for sensitive information

## 🐛 Troubleshooting

### Common Issues

1. "Failed to open database":
   - Verify your password is correct
   - Ensure the .kdbx file path is correct
   - Check if the file is accessible

2. "Entry not found":
   - Verify the entry name matches exactly with KeePass entry
   - Check for any typos in the entry name

3. "TOTP setup not found":
   - Ensure the entry has a valid TOTP URI
   - Verify the TOTP setup in KeePass GUI



### Best Practices for Java Integration

1. **Error Handling**:
   - Always check the process exit code
   - Handle both stdout and stderr
   - Implement proper timeout mechanisms
   - Consider implementing retries for transient failures

2. **Security**:
   - Store the KeePass database password securely
   - Consider using Java's security frameworks for password management
   - Avoid passing sensitive data through command-line arguments in production
   - Use environment variables or configuration files for paths

3. **Performance**:
   - Cache the Process object if making frequent calls
   - Consider implementing a connection pool pattern for multiple requests
   - Implement proper cleanup of resources

4. **Deployment**:
   - Include the executable in your application's resources
   - Ensure proper file permissions on Linux systems
   - Consider platform-specific paths and commands
   - Document system requirements and dependencies

## �📚 Technical Details

### Project Structure
```
keypasscli/
├── keepass_totp_cli/     # Main package directory
│   ├── __init__.py      # Package initialization and version info
│   └── cli.py          # Main CLI implementation
├── build.py            # Script to build executable
├── requirements.txt    # Python dependencies
├── pyproject.toml     # Project configuration
└── README.md          # Documentation

# Generated directories (ignored by git):
├── build/             # Build artifacts
└── dist/             # Contains the final executable
```

### Error Handling

The script implements comprehensive error handling:
- Database access validation
- Entry existence checking
- TOTP setup validation
- Exception handling for all operations

## 📜 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [PyKeePass](https://github.com/libkeepass/pykeepass) - Python library for KeePass
- [PyOTP](https://github.com/pyotp/pyotp) - Python One-Time Password library

## 🔄 Version History

- 1.2.0 (Current)
  - Added cross-platform executable support
  - Java integration examples
  - Improved error messages
  - Enhanced platform-specific path handling

- 1.1.0
  - Added Linux support
  - Enhanced security features
  - Better password handling
  - Updated documentation

- 1.0.0 - Initial release
  - Basic TOTP generation
  - Error handling
  - Command line interface
  - Windows support
