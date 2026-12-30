import psutil  #process utility

import platform

print("Processor: ",platform.processor())
print("Architecture: ",platform.machine())
print("physical cores: ",psutil.cpu_count(logical=False))
print("Logical cores: ",psutil.cpu_count(logical=True))


RAM = psutil.virtual_memory()


print("Total RAM: ",RAM.total / (1024 ** 3), "GB" )

HDD = psutil.disk_usage("/")

print("TOTAL Disk Size: ", HDD.total / (1024 ** 3), "GB")
print("USED Disk Size: ", HDD.used / (1024 ** 3), "GB")
print("FREE Disk Size: ", HDD.free / (1024 ** 3), "GB")