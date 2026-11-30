# app/admin_utils.py
import logging
import shutil
import datetime
import os

def init_logger(log_file="msms.log"):
    """Configures the root logger to write to a file."""
    # Configure basic logging. Set the level to INFO.
    # Set the format to include a timestamp, level name, and message.
    # Set the output file (handler).
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        filename=log_file,
        filemode='a'  # Append to the log file
    )
    logging.info("="*50)
    logging.info("MSMS Application Started")
    logging.info("="*50)
    print(f"Logging configured. Outputting to {log_file}")

def backup_data(data_path="data/msms.json", backup_dir="data/backups"):
    """Creates a timestamped backup of the main data file."""
    # Check if the backup directory exists, and create it if it doesn't.
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)
        logging.info(f"Backup directory created: {backup_dir}")
    
    # Create a timestamp string (e.g., YYYY-MM-DD_HH-MM-SS).
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_filename = f"msms_backup_{timestamp}.json"
    backup_filepath = os.path.join(backup_dir, backup_filename)
    
    try:
        # Use shutil.copy() to copy the data_path to the backup_filepath.
        shutil.copy(data_path, backup_filepath)
        # Use the logging module to record this event.
        logging.info(f"Data successfully backed up to {backup_filepath}")
        print(f"Backup created: {backup_filepath}")
        return True
    except FileNotFoundError:
        # Log if the source file doesn't exist
        logging.error(f"Source file not found: {data_path}")
        print(f"Error: Source file not found: {data_path}")
        return False
    except Exception as e:
        # Log any errors that occur during the backup process.
        logging.error(f"Failed to create backup: {e}")
        print(f"Error: Failed to create backup: {e}")
        return False