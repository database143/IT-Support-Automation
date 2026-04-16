# IT Support Automation: System Health Check

## Description
This is a Python-based automation tool designed for IT Support Engineers to quickly assess the health of a Windows workstation. It monitors critical system resources including Disk Space, RAM usage, and CPU load.

## Features
* **OS Identification:** Displays the current operating system version.
* **Storage Monitoring:** Reports free vs. total disk space.
* **Resource Tracking:** Real-time monitoring of RAM and CPU percentages.
* **Alert System:** Automatically warns the user if memory usage exceeds 80%.

## Technologies Used
* Python 3
* psutil library
* platform and shutil (Standard Libraries)

## How to Run
1. Ensure Python is installed.
2. Install dependencies: `pip install psutil`
3. Run the script: `python health_check.py`
