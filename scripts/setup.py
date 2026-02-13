#!/usr/bin/env python3
"""
Setup script for Batch Analytics Platform.
Generates secure keys and validates environment configuration.
"""

import os
import sys
import secrets
import base64
from cryptography.fernet import Fernet
import argparse


def generate_fernet_key():
    """Generate a secure Fernet key for Airflow."""
    return Fernet.generate_key().decode()


def generate_secret_key():
    """Generate a secure secret key."""
    return secrets.token_urlsafe(32)


def generate_password(length=32):
    """Generate a secure password."""
    return secrets.token_urlsafe(length)


def validate_env_file(env_file_path):
    """Validate that .env file has been properly configured."""
    if not os.path.exists(env_file_path):
        return False, "Environment file does not exist"
    
    with open(env_file_path, 'r') as f:
        content = f.read()
    
    # Check for placeholder values
    placeholders = [
        'CHANGE_THIS_',
        'your_',
        'GENERATE_NEW_',
        'here'
    ]
    
    for placeholder in placeholders:
        if placeholder in content:
            return False, f"Found placeholder '{placeholder}' in environment file"
    
    return True, "Environment file is properly configured"


def create_env_file(env_file_path, force=False):
    """Create a new .env file with secure values."""
    if os.path.exists(env_file_path) and not force:
        print(f"Environment file {env_file_path} already exists.")
        print("Use --force to overwrite.")
        return False
    
    # Generate secure values
    fernet_key = generate_fernet_key()
    secret_key = generate_secret_key()
    postgres_password = generate_password()
    minio_password = generate_password()
    airflow_password = generate_password()
    
    env_content = f"""# PostgreSQL Configuration
POSTGRES_USER=airflow_user
POSTGRES_PASSWORD={postgres_password}
POSTGRES_DB=analytics_warehouse
POSTGRES_HOST=postgres
POSTGRES_PORT=5432

# MinIO Configuration
MINIO_ROOT_USER=analytics_admin
MINIO_ROOT_PASSWORD={minio_password}
MINIO_ENDPOINT=http://minio:9000
MINIO_BUCKET_NAME=raw-data

# Airflow Configuration
FERNET_KEY={fernet_key}
AIRFLOW_SECRET_KEY={secret_key}
AIRFLOW_USER=admin
AIRFLOW_PASSWORD={airflow_password}

# MinIO S3 Connection for Airflow
MINIO_CONNECTION=s3://analytics_admin:{minio_password}@minio:9000

# Data Pipeline Configuration
DATA_GENERATION_EVENTS=10000
DUPLICATE_RATE=0.15
EXPORT_PATH=./docs/
LOG_LEVEL=INFO
"""
    
    with open(env_file_path, 'w') as f:
        f.write(env_content)
    
    print(f"✅ Created secure environment file: {env_file_path}")
    print(f"📝 Generated passwords and keys have been saved.")
    print(f"🔐 Keep this file secure and never commit it to version control.")
    
    return True


def main():
    parser = argparse.ArgumentParser(description='Setup Batch Analytics Platform')
    parser.add_argument('--create-env', action='store_true', 
                       help='Create new .env file with secure values')
    parser.add_argument('--force', action='store_true',
                       help='Force overwrite existing .env file')
    parser.add_argument('--validate', action='store_true',
                       help='Validate existing .env file')
    parser.add_argument('--env-file', default='.env',
                       help='Path to environment file (default: .env)')
    
    args = parser.parse_args()
    
    if args.create_env:
        create_env_file(args.env_file, args.force)
    elif args.validate:
        is_valid, message = validate_env_file(args.env_file)
        if is_valid:
            print(f"✅ {message}")
            sys.exit(0)
        else:
            print(f"❌ {message}")
            sys.exit(1)
    else:
        print("Batch Analytics Platform Setup")
        print("")
        print("Usage:")
        print("  python setup.py --create-env     Create new .env file")
        print("  python setup.py --validate       Validate .env file")
        print("  python setup.py --create-env --force  Overwrite existing .env")
        print("")
        print("Examples:")
        print("  # Create initial environment")
        print("  python setup.py --create-env")
        print("")
        print("  # Validate configuration before starting")
        print("  python setup.py --validate")


if __name__ == '__main__':
    main()
