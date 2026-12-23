# Script: 023_backup_mysql_database.py

import os
import subprocess

def backup_mysql_db(db_name, db_user, db_password, backup_path):
    """
    Creates a backup of a MySQL database using mysqldump.
    :param db_name: Name of the database to back up.
    :param db_user: Username for the MySQL database.
    :param db_password: Password for the MySQL database.
    :param backup_path: Path to save the backup file.
    """
    # The environment keeps the password out of the process list
    env = {**os.environ, "MYSQL_PWD": db_password}
    try:
        with open(backup_path, "w") as backup_file:
            subprocess.run(
                ["mysqldump", "-u", db_user, db_name],
                env=env, stdout=backup_file, stderr=subprocess.PIPE, text=True, check=True
            )
        print(f"Database '{db_name}' backed up successfully to {backup_path}")
    except subprocess.CalledProcessError as e:
        print(f"Error backing up database: {e.stderr}")
    except PermissionError:
        print("Permission denied. Run this script with appropriate permissions.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # Example usage
    db_name = 'my_database'  # Replace with your database name
    db_user = 'username'  # Replace with your database username
    db_password = os.environ['DB_PASSWORD']  # Set this in your environment
    backup_path = '/path/to/backup.sql'  # Replace with your desired backup file path
    
    backup_mysql_db(db_name, db_user, db_password, backup_path)
