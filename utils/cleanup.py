import os
import time

# Resolve path to the outputs directory
OUTPUTS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'outputs')
MAX_AGE_HOURS = 24

def cleanup_old_files():
    if not os.path.exists(OUTPUTS_DIR):
        print(f"Directory {OUTPUTS_DIR} does not exist.")
        return

    current_time = time.time()
    max_age_seconds = MAX_AGE_HOURS * 3600
    deleted_count = 0

    for filename in os.listdir(OUTPUTS_DIR):
        file_path = os.path.join(OUTPUTS_DIR, filename)
        
        # Only process files, not subdirectories
        if os.path.isfile(file_path):
            file_mtime = os.path.getmtime(file_path)
            
            # Check if file is older than the max age threshold
            if (current_time - file_mtime) > max_age_seconds:
                try:
                    os.remove(file_path)
                    print(f"Deleted old file: {filename}")
                    deleted_count += 1
                except Exception as e:
                    print(f"Error deleting {filename}: {e}")

    print(f"Cleanup complete. Deleted {deleted_count} files.")

if __name__ == '__main__':
    cleanup_old_files()
