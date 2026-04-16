import shutil
import psutil
import platform

def check_system_stats():
    print("="*30)
    print(" SYSTEM HEALTH REPORT ")
    print("="*30)

    # Check Operating System
    print(f"OS: {platform.system()} {platform.release()}")

    # Check Disk Space
    total, used, free = shutil.disk_usage("/")
    print(f"Disk Space: {free // (2**30)} GB free out of {total // (2**30)} GB")

    # Check RAM/Memory Usage
    memory = psutil.virtual_memory()
    print(f"RAM Usage: {memory.percent}%")

    # Check CPU Usage
    cpu_load = psutil.cpu_percent(interval=1)
    print(f"CPU Load: {cpu_load}%")

    # Logic: Alert if something is wrong
    if memory.percent > 80:
        print("STATUS: WARNING - High Memory Usage!")
    else:
        print("STATUS: Healthy")
    print("="*30)

if __name__ == "__main__":
    check_system_stats()
    input("\nPress Enter to exit...")
