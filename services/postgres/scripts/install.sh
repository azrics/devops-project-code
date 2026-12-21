#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

# Ensure the script is run as root
if [ "$EUID" -ne 0 ]; then
  echo "Please run this script as root or with sudo."
  exit 1
fi

echo "=== PostgreSQL Setup Configuration ==="

# Prompt for Database Name (with default fallback)
read -p "Enter database name [app_database]: " DB_NAME
DB_NAME=${DB_NAME:-app_database}

# Prompt for Database User (with default fallback)
read -p "Enter database username [app_user]: " DB_USER
DB_USER=${DB_USER:-app_user}

# Prompt for Password silently (-s hides keystrokes) and confirm
while true; do
    read -s -p "Enter password for '${DB_USER}': " DB_PASS
    echo
    if [ -z "$DB_PASS" ]; then
        echo "Password cannot be empty. Please try again."
        continue
    fi

    read -s -p "Confirm password: " DB_PASS_CONFIRM
    echo
    if [ "$DB_PASS" = "$DB_PASS_CONFIRM" ]; then
        break
    else
        echo "Passwords do not match. Please try again."
    fi
done

echo "--------------------------------------------------"
echo "Updating package lists..."
apt-get update -y

echo "Installing PostgreSQL and contrib extensions..."
apt-get install -y postgresql postgresql-contrib

echo "Starting and enabling PostgreSQL service..."
systemctl start postgresql
systemctl enable postgresql

echo "Creating database and user..."
# Escape single quotes in the password to prevent SQL syntax issues
SAFE_PASS=$(printf "%s" "$DB_PASS" | sed "s/'/''/g")

sudo -u postgres psql <<EOF
CREATE USER "${DB_USER}" WITH PASSWORD '${SAFE_PASS}';
CREATE DATABASE "${DB_NAME}" OWNER "${DB_USER}";
GRANT ALL PRIVILEGES ON DATABASE "${DB_NAME}" TO "${DB_USER}";
EOF

# Unset sensitive variables from memory
unset DB_PASS DB_PASS_CONFIRM SAFE_PASS

echo "--------------------------------------------------"
echo "PostgreSQL installation complete!"
echo "Database: ${DB_NAME}"
echo "User:     ${DB_USER}"
echo "--------------------------------------------------"